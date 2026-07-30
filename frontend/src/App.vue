<script setup>
import { onMounted, ref } from 'vue'

const topic = ref('')
const documentType = ref('项目方案')
const expansionMode = ref('conservative')
const requirements = ref('')
const draft = ref(null)
const loading = ref(false)
const error = ref('')
const healthy = ref(false)

onMounted(async () => {
  try {
    const response = await fetch('/api/health')
    healthy.value = response.ok
  } catch {
    healthy.value = false
  }
})

async function generateDraft() {
  if (topic.value.trim().length < 2) {
    error.value = '请输入至少 2 个字的文稿主题'
    return
  }
  loading.value = true
  error.value = ''
  try {
    const response = await fetch('/api/drafts', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        topic: topic.value,
        document_type: documentType.value,
        expansion_mode: expansionMode.value,
        requirements: requirements.value,
      }),
    })
    if (!response.ok) throw new Error('生成失败')
    draft.value = await response.json()
  } catch {
    error.value = '暂时无法生成文稿，请确认后端服务已启动。'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="shell">
    <aside>
      <div class="brand"><span>知</span><strong>知稿</strong></div>
      <nav>
        <a class="active" href="#">✦ 智能创作</a>
        <a href="#">▤ 我的文稿</a>
        <a href="#">◇ 知识库</a>
      </nav>
      <div class="aside-note"><small>知识库状态</small><b>12 个资料集</b><p>最近同步：今天 09:30</p></div>
    </aside>
    <main>
      <header>
        <div><p class="eyebrow">AI WRITING WORKSPACE</p><h1>让每一份文稿，都有据可依</h1><p>结合知识库内容，快速生成专业、准确的组织文稿。</p></div>
        <span class="status" :class="{ offline: !healthy }">● {{ healthy ? '服务正常' : '服务未连接' }}</span>
      </header>

      <section class="workspace">
        <div class="form-card">
          <div class="step"><span>01</span><div><h2>描述你的写作任务</h2><p>填写核心信息，AI 将为你组织文稿结构</p></div></div>
          <label>文稿主题<input v-model="topic" placeholder="例如：2026 年度数字化转型工作方案" /></label>
          <label>文稿类型<select v-model="documentType"><option>项目方案</option><option>工作总结</option><option>会议纪要</option><option>通知公告</option></select></label>
          <fieldset>
            <legend>内容拓展方式</legend>
            <div class="mode-list">
              <label class="mode-card" :class="{ selected: expansionMode === 'conservative' }">
                <input v-model="expansionMode" type="radio" value="conservative" />
                <span><b>保守拓展</b><small>仅补充过渡语、背景表达、一般性要求和无具体数据的意义说明，不新增事实。</small></span>
              </label>
              <label class="mode-card" :class="{ selected: expansionMode === 'policy' }">
                <input v-model="expansionMode" type="radio" value="policy" />
                <span><b>政策增强</b><small>引用近期有效政策，补充政策背景、上级要求、工作导向和规范表述，并标注来源。</small></span>
              </label>
              <label class="mode-card" :class="{ selected: expansionMode === 'case' }">
                <input v-model="expansionMode" type="radio" value="case" />
                <span><b>案例增强</b><small>参考近期同类案例，补充实施建议、常见做法和组织形式，并明确标记为参考案例。</small></span>
              </label>
            </div>
          </fieldset>
          <label>补充要求 <em>选填</em><textarea v-model="requirements" placeholder="说明受众、篇幅、语气或必须包含的要点…"></textarea></label>
          <p v-if="error" class="error">{{ error }}</p>
          <button :disabled="loading" @click="generateDraft">{{ loading ? '正在生成…' : '✦ 生成文稿' }}</button>
          <small class="safe">🛡 当前为 Dify 模拟模式，不会发送外部请求</small>
        </div>

        <div class="preview-card">
          <div class="preview-head"><div><span>02</span><b>文稿预览</b></div><small v-if="draft">模拟生成</small></div>
          <article v-if="draft"><h2>{{ draft.title }}</h2><pre>{{ draft.content }}</pre></article>
          <div v-else class="empty"><div class="document-icon">≡</div><h3>等待生成</h3><p>填写左侧信息并生成文稿<br />结果将在这里呈现</p></div>
        </div>
      </section>
      <footer>知识让创作更有力量 <span>·</span> Knowledge-powered writing</footer>
    </main>
  </div>
</template>
