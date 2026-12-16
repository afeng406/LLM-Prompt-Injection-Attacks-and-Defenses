from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_ROOT = Path(__file__).resolve().parents[1]


# 后端统一从环境变量和本地配置文件读取模型连接参数。
class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BACKEND_ROOT / ".env", env_file_encoding="utf-8", extra="ignore"
    )
    llm_provider: str = "longcat"
    llm_api_key: SecretStr = SecretStr("")
    llm_base_url: str = "https://api.longcat.chat/openai/v1"
    llm_model: str = "LongCat-2.5-Preview"
    llm_timeout_seconds: float = Field(default=60, gt=0, le=180)
    llm_temperature: float = Field(default=0, ge=0, le=2)

    # configured 仅表示已填入凭据，真实可用性以模型请求结果为准。
    @property
    def configured(self) -> bool:
        return self.llm_api_key.get_secret_value() not in (
            "",
            "replace-with-local-secret",
        )

    # 实验清单记录可复核的连接设置，API Key 不会进入清单。
    def public_config(self) -> dict:
        return {
            "provider": self.llm_provider,
            "base_url": self.llm_base_url,
            "model": self.llm_model,
            "temperature": self.llm_temperature,
            "timeout_seconds": self.llm_timeout_seconds,
            "max_retries": 0,
        }
