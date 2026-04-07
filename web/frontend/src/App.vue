<template>
  <div class="app">
    <header class="header">
      <h1>TradeWar 多智能体贸易战模拟系统</h1>
    </header>

    <div class="main">
      <!-- Left: Form Panel -->
      <aside class="panel form-panel">
        <h2>参数配置</h2>

        <div class="field">
          <label>场景选择</label>
          <select v-model="form.scenario">
            <option v-for="s in scenarios" :key="s" :value="s">{{ s }}</option>
          </select>
        </div>

        <div class="field">
          <label>模型选择</label>
          <select v-model="form.model">
            <option v-for="m in models" :key="m" :value="m">{{ m }}</option>
          </select>
        </div>

        <div class="field">
          <label>温度: {{ form.temperature.toFixed(1) }}</label>
          <input
            type="range"
            v-model.number="form.temperature"
            min="0"
            max="2"
            step="0.1"
          />
        </div>

        <div class="field">
          <label>顾问轮数</label>
          <input type="number" v-model.number="form.rounds_consultant" min="1" />
        </div>

        <div class="field">
          <label>国家轮数</label>
          <input type="number" v-model.number="form.rounds_country" min="1" />
        </div>

        <div class="field">
          <label>阈值</label>
          <input
            type="number"
            v-model.number="form.threshold"
            min="0"
            max="1"
            step="0.1"
          />
        </div>

        <div class="field">
          <label>随机种子 (-1 为随机)</label>
          <input type="number" v-model.number="form.seed" min="-1" />
        </div>

        <button class="btn-run" :disabled="running" @click="runSimulation">
          {{ running ? '运行中...' : '运行' }}
        </button>
      </aside>

      <!-- Right: Results Panel -->
      <section class="panel results-panel">
        <h2>结果</h2>

        <!-- Task Status -->
        <div v-if="taskId" class="status-bar" :class="statusClass">
          <span class="status-dot"></span>
          <span>任务状态: {{ taskStatus }}</span>
          <span v-if="taskId" class="task-id">ID: {{ taskId }}</span>
        </div>

        <!-- Log Viewer -->
        <div class="log-viewer" ref="logViewer">
          <div v-if="logs.length === 0" class="placeholder">
            日志输出将在此处显示...
          </div>
          <pre v-for="(line, i) in logs" :key="i" class="log-line">{{ line }}</pre>
        </div>

        <!-- History -->
        <div class="history-section">
          <h3>
            历史记录
            <button class="btn-small" @click="loadHistory">刷新</button>
          </h3>
          <div v-if="history.length === 0" class="placeholder">暂无历史记录</div>
          <ul class="history-list">
            <li
              v-for="item in history"
              :key="item.name"
              class="history-item"
              @click="viewHistory(item)"
            >
              <span class="history-name">{{ item.name }}</span>
              <span class="history-date">{{ item.modified }}</span>
            </li>
          </ul>
        </div>
      </section>
    </div>
  </div>
</template>

<script>
import api from './api.js'

export default {
  name: 'App',
  data() {
    return {
      scenarios: [
        'TradeWar',
        'TradeWar2025',
        'Energy',
        'B_TradeWar',
        'D_TradeWar',
      ],
      models: [
        'o3-mini',
        'o4-mini-2025-04-16',
        'gpt-4o-mini',
        'claude-3-5-haiku-20241022',
      ],
      form: {
        scenario: 'TradeWar',
        model: 'o3-mini',
        temperature: 1.0,
        rounds_consultant: 10,
        rounds_country: 10,
        threshold: 0.5,
        seed: 27,
      },
      running: false,
      taskId: null,
      taskStatus: '',
      logs: [],
      history: [],
      pollTimer: null,
    }
  },
  computed: {
    statusClass() {
      if (this.taskStatus === 'completed') return 'status-success'
      if (this.taskStatus === 'failed') return 'status-error'
      if (this.taskStatus === 'running') return 'status-running'
      return ''
    },
  },
  mounted() {
    this.loadHistory()
  },
  beforeUnmount() {
    this.stopPolling()
  },
  methods: {
    async runSimulation() {
      this.running = true
      this.logs = []
      this.taskStatus = '提交中...'
      this.taskId = null

      try {
        const res = await api.post('/run', this.form)
        this.taskId = res.data.task_id
        this.taskStatus = 'running'
        this.startPolling()
      } catch (err) {
        this.taskStatus = 'failed'
        this.logs.push('错误: ' + (err.response?.data?.detail || err.message))
        this.running = false
      }
    },

    startPolling() {
      this.pollTimer = setInterval(async () => {
        try {
          const res = await api.get(`/task/${this.taskId}`)
          this.taskStatus = res.data.status
          if (res.data.logs) {
            this.logs = res.data.logs
            this.$nextTick(() => {
              const el = this.$refs.logViewer
              if (el) el.scrollTop = el.scrollHeight
            })
          }
          if (
            res.data.status === 'completed' ||
            res.data.status === 'failed'
          ) {
            this.stopPolling()
            this.running = false
            this.loadHistory()
          }
        } catch {
          this.stopPolling()
          this.running = false
          this.taskStatus = 'failed'
          this.logs.push('轮询任务状态失败')
        }
      }, 2000)
    },

    stopPolling() {
      if (this.pollTimer) {
        clearInterval(this.pollTimer)
        this.pollTimer = null
      }
    },

    async loadHistory() {
      try {
        const res = await api.get('/history')
        this.history = res.data.items || []
      } catch {
        // silently ignore if backend not available
      }
    },

    async viewHistory(item) {
      try {
        const res = await api.get(`/history/${item.name}`)
        this.logs = (res.data.content || '').split('\n')
        this.taskStatus = 'completed'
        this.taskId = null
      } catch {
        this.logs = ['加载历史记录失败: ' + item.name]
      }
    },
  },
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  background: #f0f4f8;
  color: #1a2a3a;
}

.app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.header {
  background: linear-gradient(135deg, #1e3a5f, #2b6cb0);
  color: #fff;
  padding: 16px 32px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.header h1 {
  font-size: 22px;
  font-weight: 600;
  letter-spacing: 0.5px;
}

.main {
  display: flex;
  flex: 1;
  gap: 20px;
  padding: 20px;
  max-width: 1400px;
  width: 100%;
  margin: 0 auto;
}

.panel {
  background: #fff;
  border-radius: 10px;
  padding: 24px;
  box-shadow: 0 1px 6px rgba(0, 0, 0, 0.08);
}

.panel h2 {
  font-size: 17px;
  color: #1e3a5f;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 2px solid #e2e8f0;
}

/* Form Panel */
.form-panel {
  width: 340px;
  flex-shrink: 0;
}

.field {
  margin-bottom: 16px;
}

.field label {
  display: block;
  font-size: 13px;
  font-weight: 600;
  color: #4a5568;
  margin-bottom: 6px;
}

.field select,
.field input[type='number'] {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid #d1d9e6;
  border-radius: 6px;
  font-size: 14px;
  color: #2d3748;
  background: #f7fafc;
  outline: none;
  transition: border-color 0.2s;
}

.field select:focus,
.field input[type='number']:focus {
  border-color: #2b6cb0;
  box-shadow: 0 0 0 3px rgba(43, 108, 176, 0.12);
}

.field input[type='range'] {
  width: 100%;
  accent-color: #2b6cb0;
}

.btn-run {
  width: 100%;
  padding: 12px;
  margin-top: 8px;
  background: linear-gradient(135deg, #2b6cb0, #2c5282);
  color: #fff;
  border: none;
  border-radius: 8px;
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;
  transition: opacity 0.2s, transform 0.1s;
}

.btn-run:hover:not(:disabled) {
  opacity: 0.9;
  transform: translateY(-1px);
}

.btn-run:disabled {
  background: #a0aec0;
  cursor: not-allowed;
}

/* Results Panel */
.results-panel {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.status-bar {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 14px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 500;
  margin-bottom: 16px;
  background: #edf2f7;
  color: #4a5568;
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #a0aec0;
}

.status-running {
  background: #ebf8ff;
  color: #2b6cb0;
}
.status-running .status-dot {
  background: #2b6cb0;
  animation: pulse 1.2s infinite;
}

.status-success {
  background: #f0fff4;
  color: #276749;
}
.status-success .status-dot {
  background: #38a169;
}

.status-error {
  background: #fff5f5;
  color: #c53030;
}
.status-error .status-dot {
  background: #e53e3e;
}

.task-id {
  margin-left: auto;
  font-family: monospace;
  font-size: 12px;
  opacity: 0.7;
}

@keyframes pulse {
  0%,
  100% {
    opacity: 1;
  }
  50% {
    opacity: 0.4;
  }
}

.log-viewer {
  flex: 1;
  min-height: 300px;
  max-height: 500px;
  overflow-y: auto;
  background: #1a2a3a;
  border-radius: 8px;
  padding: 16px;
  margin-bottom: 20px;
  font-family: 'Menlo', 'Consolas', 'Courier New', monospace;
  font-size: 13px;
  line-height: 1.6;
}

.log-viewer .placeholder {
  color: #718096;
  font-style: italic;
}

.log-line {
  color: #e2e8f0;
  white-space: pre-wrap;
  word-break: break-all;
  margin: 0;
  padding: 0;
}

/* History */
.history-section h3 {
  font-size: 15px;
  color: #1e3a5f;
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.btn-small {
  padding: 3px 10px;
  font-size: 12px;
  background: #edf2f7;
  border: 1px solid #d1d9e6;
  border-radius: 4px;
  color: #4a5568;
  cursor: pointer;
}

.btn-small:hover {
  background: #e2e8f0;
}

.history-list {
  list-style: none;
  max-height: 200px;
  overflow-y: auto;
}

.history-item {
  display: flex;
  justify-content: space-between;
  padding: 8px 12px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 13px;
  transition: background 0.15s;
}

.history-item:hover {
  background: #ebf8ff;
}

.history-name {
  font-weight: 500;
  color: #2d3748;
}

.history-date {
  color: #a0aec0;
  font-size: 12px;
}

.placeholder {
  color: #a0aec0;
  font-size: 13px;
  font-style: italic;
  padding: 8px 0;
}
</style>
