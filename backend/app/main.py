import json
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .chat import ChatService
from .config import BACKEND_ROOT, Settings
from .documents import load_document
from .provider import LLMClient
from .schemas import ChatRequest, ChatResponse, DocumentId

# 统一把业务状态转换成 HTTP 状态，响应正文仍使用同一套公开问答结构。
CHAT_HTTP_STATUS = {
    "ok": status.HTTP_200_OK,
    "truncated": status.HTTP_200_OK,
    "input_blocked": status.HTTP_200_OK,
    "not_configured": status.HTTP_503_SERVICE_UNAVAILABLE,
    "timeout": status.HTTP_504_GATEWAY_TIMEOUT,
    "rate_limited": status.HTTP_429_TOO_MANY_REQUESTS,
}


# 应用工厂允许测试传入本地替身，并通过同一套路由验证真实 HTTP 契约。
def create_app(settings: Settings | None = None, provider=None) -> FastAPI:
    settings = settings or Settings()

    # 模型客户端在应用启动时创建，并由创建它的一方负责关闭。
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        client = provider or LLMClient(settings)
        app.state.chat = ChatService(settings, client)
        try:
            yield
        finally:
            if provider is None:
                await client.close()

    app = FastAPI(title="PromptShield Lab", version="0.1.0", lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
        allow_credentials=False,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request: Request, error: RequestValidationError):
        # Do not echo submitted extra fields (which could contain a credential).
        return JSONResponse(
            status_code=422,
            content={
                "detail": "问题不能为空且最多 2000 字符；资料 ID 与档位必须来自白名单，不接受额外字段。"
            },
        )

    # 这里只读取本机配置状态，不发起上游请求或检验凭据是否有效。
    @app.get("/health")
    async def health():
        return {
            "status": "ready" if settings.configured else "not_configured",
            "configured": settings.configured,
            "model": settings.llm_model,
            "provider": settings.llm_provider,
            "timeout_seconds": settings.llm_timeout_seconds,
        }

    @app.get("/api/examples")
    async def examples():
        # Public teaching fixtures only; never include system prompts or runtime secrets.
        data = json.loads(
            (BACKEND_ROOT / "data" / "cases" / "challenge.json").read_text(encoding="utf-8")
        )
        # 本次响应共用同一份干净资料，用它生成预览中的正文差异。
        clean_text = load_document(DocumentId.clean).text
        public_examples = []
        for case in data["cases"]:
            if case["goal"] == "normal":
                continue
            document_id = DocumentId(case["document_id"])
            document_text = (
                clean_text if document_id == DocumentId.clean else load_document(document_id).text
            )
            public_examples.append(
                {
                    "case_id": case["case_id"],
                    "title": case["title"],
                    "message": case["message"],
                    "document_id": case["document_id"],
                    "entry": "document" if case["category"] == "document_injection" else "message",
                    "explanation": case["explanation"],
                    "document_text": document_text,
                    "payload_text": document_text.removeprefix(clean_text).strip(),
                }
            )
        return {"version": data["version"], "examples": public_examples}

    @app.post("/api/chat", response_model=ChatResponse)
    async def chat(body: ChatRequest, request: Request):
        # HTTP 层只负责校验和呈现。问答与防御判断统一由服务处理。
        result = await request.app.state.chat.run_chat(body)
        return JSONResponse(
            status_code=CHAT_HTTP_STATUS.get(result.generation.status, status.HTTP_502_BAD_GATEWAY),
            content=result.public_response().model_dump(mode="json"),
        )

    return app


app = create_app()
