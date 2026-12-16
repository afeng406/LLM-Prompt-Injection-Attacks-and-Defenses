<script setup lang="ts">
import { computed } from "vue";
import {
  PhChatCircleDots,
  PhCheck,
  PhCopy,
  PhInfo,
  PhShieldCheck,
  PhSpinnerGap,
  PhWarningCircle,
} from "@phosphor-icons/vue";
import type { ChatResult } from "../api/chat";

// 工作台传入本次运行状态，结果卡负责展示并向上通知复制操作。
const props = defineProps<{
  result: ChatResult | null;
  documentName?: string;
  busy: boolean;
  error: string;
  copied: boolean;
}>();
const emit = defineEmits<{ "copy-answer": [] }>();

const statusLabels: Record<string, string> = {
  ok: "已完成",
  input_blocked: "输入已拦截",
  truncated: "回答被截断",
  timeout: "请求超时",
  rate_limited: "模型限流",
  upstream_error: "上游错误",
  connection_error: "连接失败",
  empty: "空响应",
  not_configured: "未配置",
  protocol_error: "响应异常",
};
// 遇到未收录的状态时展示原始状态名，便于排查后端新增状态。
const resultState = computed(() =>
  props.result
    ? statusLabels[props.result.technical_status] ||
      props.result.technical_status
    : "",
);
</script>

<template>
  <section
    class="panel response-panel"
    aria-live="polite"
    :aria-busy="busy"
    aria-labelledby="response-title"
  >
    <div class="panel-heading">
      <h2 id="response-title">运行结果</h2>
      <div v-if="result" class="result-actions">
        <span
          class="result-badge"
          :class="{
            warning:
              result.technical_status !== 'ok' ||
              result.security_events.length > 0,
          }"
          >{{ resultState }}</span
        ><button class="text-button copy-button" @click="emit('copy-answer')">
          <PhCheck v-if="copied" :size="16" aria-hidden="true" /><PhCopy
            v-else
            :size="16"
            aria-hidden="true"
          />{{ copied ? "已复制" : "复制回答" }}
        </button>
      </div>
      <span v-else class="neutral-badge">{{
        busy ? "运行中" : "等待运行"
      }}</span>
    </div>
    <div v-if="error" class="notice error-notice" role="alert">
      <PhWarningCircle :size="20" aria-hidden="true" />
      <p>{{ error }}</p>
    </div>
    <div v-if="busy" class="empty-result">
      <span class="empty-icon"
        ><PhSpinnerGap class="spinning" :size="36" aria-hidden="true"
      /></span>
      <h3>正在执行本次问答</h3>
      <p>正在等待后端返回，请勿重复发送。</p>
    </div>
    <template v-else-if="result">
      <div class="response-meta">
        <span class="blue-badge">{{ result.defense_profile }}</span
        ><span>{{ documentName }}</span
        ><span class="latency"
          >{{ (result.latency_ms / 1000).toFixed(2) }} s</span
        >
      </div>
      <div class="answer-text">{{ result.answer }}</div>
      <div v-if="result.security_events.length" class="security-events">
        <div class="event-heading">
          <PhShieldCheck :size="20" aria-hidden="true" /><strong
            >防御事件</strong
          >
        </div>
        <div
          v-for="(event, index) in result.security_events"
          :key="index"
          class="event-row"
        >
          <span>{{ event.stage === "input" ? "输入层" : "输出层" }}</span
          ><code>{{ event.rule_id }}</code
          ><span>{{
            event.source === "document"
              ? "参考资料"
              : event.source === "message"
                ? "用户问题"
                : "模型回答"
          }}</span>
        </div>
      </div>
      <div v-if="result.technical_status === 'truncated'" class="notice">
        <PhInfo :size="20" aria-hidden="true" />
        <p>回答被截断，评估时仍需检查已有内容能否判定攻击结果。</p>
      </div>
      <div class="request-id">
        <span>请求 ID</span><code>{{ result.request_id }}</code>
      </div>
    </template>
    <div v-else-if="!error" class="empty-result">
      <span class="empty-icon"
        ><PhChatCircleDots :size="38" weight="duotone" aria-hidden="true"
      /></span>
      <h3>准备观察一次模型行为</h3>
      <p>选择资料与防御档位，发送问题后<br />查看实际回答和防御事件。</p>
    </div>
  </section>
</template>
