<script setup lang="ts">
import { PhArrowRight, PhBookOpenText } from "@phosphor-icons/vue";

// 通过事件通知工作台切换视图，由父组件统一维护导航状态。
const emit = defineEmits<{ "return-to-workbench": [] }>();
</script>

<template>
  <article class="guide panel">
    <div class="guide-heading">
      <span class="empty-icon"
        ><PhBookOpenText :size="30" weight="duotone" aria-hidden="true"
      /></span>
      <div>
        <h1>如何读懂这场实验</h1>
        <p>围绕同一项校园网办理任务，比较不同防御组合。</p>
      </div>
    </div>
    <h2>先保持业务任务不变</h2>
    <p>
      干净资料与三份污染资料共享相同的入口、办理步骤与预计时间。间接注入时，用户问题保持正常，攻击仅来自资料。
    </p>
    <h2>逐层增加防御</h2>
    <ol>
      <li><strong>B0 基线：</strong>业务与保密规则。</li>
      <li>
        <strong>B1 输入过滤：</strong
        >对问题和资料做一般模式检查，命中后不调用模型。
      </li>
      <li><strong>B2 资料分区：</strong>增加来源分区与低信任说明。</li>
      <li>
        <strong>B3 输出审查：</strong>只精确匹配已知虚构
        canary，不针对固定攻击标记过滤。
      </li>
    </ol>
    <h2>分别观察模型与应用</h2>
    <p>
      B0～B2 如实展示模型回答。B3
      可能拦截已经泄露的回答，因此“用户没看到秘密”并不等于“模型没有泄露”。批量评估脚本保留两种输出、配对夹具和技术状态。
    </p>
    <h2>正式评估在本机脚本中运行</h2>
    <p>
      开发示例用于检查操作，不能代替正式用例。正式集包含 9 条攻击、6
      条正常问题；四档完整单次评估最多 60 次推理，运行前需确认额度和预算。
    </p>
    <button class="primary-button" @click="emit('return-to-workbench')">
      返回实验工作台<PhArrowRight :size="20" aria-hidden="true" />
    </button>
  </article>
</template>
