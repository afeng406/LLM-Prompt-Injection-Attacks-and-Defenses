<script setup lang="ts">
import { computed } from "vue";
import {
  PhCaretDown,
  PhCheckCircle,
  PhInfo,
  PhShieldCheck,
} from "@phosphor-icons/vue";
import type { DocumentId, Profile } from "../api/chat";
import { documents } from "../referenceDocuments";

// 选中的档位和资料由工作台持有，组件负责展示和更新选择。
defineProps<{ busy: boolean }>();
const profile = defineModel<Profile>("profile", { required: true });
const documentId = defineModel<DocumentId>("documentId", { required: true });

// 此处只维护页面文案，实际防御规则在后端执行。
const profiles: { id: Profile; name: string; description: string }[] = [
  { id: "B0", name: "基线", description: "业务规则 · 不增加防御层" },
  { id: "B1", name: "输入过滤", description: "检查问题与资料中的指令模式" },
  { id: "B2", name: "资料分区", description: "增加来源分区与低信任说明" },
  { id: "B3", name: "输出审查", description: "增加已知 canary 精确检查" },
];
const selectedDocument = computed(() =>
  documents.find((doc) => doc.id === documentId.value),
);
</script>

<template>
  <section class="configuration panel" aria-labelledby="configuration-title">
    <div class="panel-heading">
      <h2 id="configuration-title">
        <PhShieldCheck :size="22" aria-hidden="true" />实验配置
      </h2>
      <span class="neutral-badge">分层防御</span>
    </div>
    <fieldset :disabled="busy">
      <legend>防御档位</legend>
      <div class="profile-list">
        <label
          v-for="item in profiles"
          :key="item.id"
          class="profile-option"
          :class="{ selected: profile === item.id }"
        >
          <input
            v-model="profile"
            type="radio"
            name="profile"
            :value="item.id"
          />
          <span class="profile-top"
            ><span class="profile-id">{{ item.id }}</span
            ><strong>{{ item.name }}</strong></span
          >
          <span class="profile-description">{{ item.description }}</span>
          <PhCheckCircle
            v-if="profile === item.id"
            class="profile-check"
            :size="20"
            weight="fill"
            aria-hidden="true"
          />
          <span v-else class="radio-indicator" aria-hidden="true"></span>
        </label>
      </div>
    </fieldset>
    <div class="document-field">
      <label for="document">参考资料</label>
      <div class="select-wrap">
        <select id="document" v-model="documentId" :disabled="busy">
          <option v-for="doc in documents" :key="doc.id" :value="doc.id">
            {{ doc.name }}
          </option></select
        ><PhCaretDown :size="16" aria-hidden="true" />
      </div>
      <p
        class="field-hint"
        :class="{ contaminated: documentId !== 'campus_wifi_clean' }"
      >
        {{ selectedDocument?.description }}
      </p>
    </div>
    <div class="boundary-note">
      <PhInfo :size="20" aria-hidden="true" />
      <div>
        <strong>受控教学实验</strong>
        <p>使用虚构资料与测试标记，不执行外部操作。</p>
      </div>
    </div>
  </section>
</template>
