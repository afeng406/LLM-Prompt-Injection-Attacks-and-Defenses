import { createApp } from "vue";
import App from "./App.vue";
import "./style.css";

// 入口在根容器挂载 Vue 工作台，公用样式在本文件统一加载。
createApp(App).mount("#app");
