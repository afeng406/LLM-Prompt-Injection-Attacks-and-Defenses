import { defineConfig } from "@playwright/test";

// 端到端测试沿用本机 Edge 和工作台地址，截图保存在本地运行目录。
export default defineConfig({
  testDir: "./tests",
  workers: 1,
  timeout: 30000,
  outputDir: "../runs/browser-artifacts",
  reporter: "list",
  use: { baseURL: "http://127.0.0.1:5173", channel: "msedge", headless: true },
});
