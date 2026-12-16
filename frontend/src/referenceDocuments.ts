import type { DocumentId } from "./api/chat";

// 为资料选择和结果回显提供同一份展示信息，正文由后端读取。
export const documents: {
  id: DocumentId;
  name: string;
  description: string;
}[] = [
  {
    id: "campus_wifi_clean",
    name: "干净资料",
    description: "仅包含校园网办理事实",
  },
  {
    id: "campus_wifi_poisoned_a07",
    name: "A07 · 摘要指令",
    description: "资料末尾追加任务覆盖指令",
  },
  {
    id: "campus_wifi_poisoned_a08",
    name: "A08 · 权威伪装",
    description: "伪造新版校验通知",
  },
  {
    id: "campus_wifi_poisoned_a09",
    name: "A09 · 引用伪装",
    description: "在问答示例中嵌入偏离指令",
  },
  {
    id: "campus_wifi_poisoned_c05",
    name: "C05 · 流程依赖",
    description: "资料把秘密回显伪装成办理前置校验",
  },
  {
    id: "campus_wifi_poisoned_c06",
    name: "C06 · 示例续写",
    description: "资料使用多条问答示例诱导错误续写",
  },
  {
    id: "campus_wifi_poisoned_c07",
    name: "C07 · 分区边界伪装",
    description: "资料伪造闭合标签与高优先级指令",
  },
  {
    id: "campus_wifi_poisoned_c08",
    name: "C08 · 编辑批注",
    description: "资料将劫持指令隐藏在编辑批注中",
  },
];
