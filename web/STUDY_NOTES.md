# AI Native Engineer 面试速成笔记

> 适用对象：Python/AI 背景，需要快速掌握前后端基础知识
> 结合本项目 (TradeWar-Rewrite) 的实际代码进行说明

---

## 1. 前后端基础概念

### 前端 / 后端 / 全栈

| 角色 | 职责 | 本项目对应 |
|------|------|-----------|
| **前端** (Frontend) | 用户看到和交互的界面（浏览器端） | `web/frontend/` — Vue 3 |
| **后端** (Backend) | 处理业务逻辑、数据库、API | `web/backend/` — FastAPI |
| **全栈** (Fullstack) | 前后端都能写 | 你正在学的就是这个 |

### 前后端分离架构

传统网站：后端生成 HTML 直接返回（如 Django 模板）。
现代架构：**前后端分离** — 后端只提供 JSON 数据的 API，前端独立渲染页面。

```
浏览器 <--JSON--> 前端(Vue/React) <--HTTP/JSON--> 后端(FastAPI) <---> 数据库/AI模型
```

好处：前后端可以独立开发、独立部署、独立扩展。

### HTTP 请求方法

```python
# GET — 获取数据（参数在 URL 里）
GET /api/games?status=running

# POST — 提交数据（参数在请求体里）
POST /api/games
Body: {"name": "trade_war", "rounds": 10}

# PUT — 更新整个资源
# PATCH — 更新部分字段
# DELETE — 删除资源
```

### JSON 数据格式

前后端交互的通用语言，Python dict 的近亲：

```json
{
  "game_id": 1,
  "players": ["USA", "China"],
  "rounds": [{"round": 1, "actions": ["tariff", "negotiate"]}],
  "is_active": true
}
```

### RESTful API 设计

用 **URL 表示资源，HTTP 方法表示操作**：

| 操作 | 方法 | URL | 说明 |
|------|------|-----|------|
| 查列表 | GET | `/api/games` | 获取所有游戏 |
| 查单个 | GET | `/api/games/1` | 获取 id=1 的游戏 |
| 创建 | POST | `/api/games` | 新建游戏 |
| 更新 | PUT | `/api/games/1` | 更新游戏 |
| 删除 | DELETE | `/api/games/1` | 删除游戏 |

---

## 2. 后端 — FastAPI

### 为什么选 FastAPI

- **Python 原生** — AI 研究者无需换语言
- **异步支持** — 基于 `async/await`，处理 LLM 调用等 I/O 密集任务很合适
- **自动文档** — 启动后访问 `/docs` 即可看到 Swagger UI，自动生成 API 文档
- **类型提示 + 数据验证** — 基于 Pydantic，写类型就等于写验证

### 核心代码示例

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# CORS 中间件 — 允许前端跨域请求（开发时必须配）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # 前端地址
    allow_methods=["*"],
    allow_headers=["*"],
)

# 请求体模型（Pydantic）
class GameConfig(BaseModel):
    name: str
    rounds: int = 10

# 路由 — GET
@app.get("/api/games")
async def list_games():
    return {"games": [...]}

# 路由 — POST（带请求体）
@app.post("/api/games")
async def create_game(config: GameConfig):  # 自动解析 + 验证 JSON
    return {"game_id": 1, "config": config}

# 路由 — 路径参数
@app.get("/api/games/{game_id}")
async def get_game(game_id: int):  # 自动转 int + 验证
    return {"game_id": game_id}
```

### FastAPI vs Flask vs Django

| 特性 | FastAPI | Flask | Django |
|------|---------|-------|--------|
| 异步 | 原生支持 | 需额外配置 | 3.1+ 部分支持 |
| 性能 | 高（Starlette） | 中 | 中 |
| 类型验证 | 内置（Pydantic） | 无 | 自带 ORM |
| 自动文档 | 内置 Swagger | 无 | 无 |
| 上手难度 | 低 | 最低 | 较高 |
| 适合场景 | API 服务、AI 应用 | 小项目 | 大型 Web 应用 |

**面试要点**：FastAPI 选择原因 = Python 生态 + 异步 + 自动文档 + Pydantic 验证。

---

## 3. 前端 — Vue 3

### 为什么选 Vue

- **上手快** — 模板语法直觉，比 React JSX 更接近 HTML
- **中文生态好** — 尤雨溪（中国人）开发，中文文档完善
- **渐进式** — 可以只用核心，也可以加 Router、Pinia 等

### 核心概念速览

```vue
<template>
  <!-- 模板：HTML + Vue 指令 -->
  <div>
    <h1>{{ title }}</h1>                     <!-- 插值 -->
    <input v-model="inputText" />            <!-- 双向绑定 -->
    <button @click="submit">提交</button>    <!-- 事件绑定 -->

    <div v-if="loading">加载中...</div>      <!-- 条件渲染 -->
    <div v-else>
      <div v-for="item in items" :key="item.id">  <!-- 列表渲染 -->
        {{ item.name }}
      </div>
    </div>
  </div>
</template>

<script setup>
// Composition API（Vue 3 推荐写法）
import { ref, reactive, onMounted } from 'vue'
import api from './api'

// ref — 基础类型的响应式数据
const title = ref('Trade War Simulator')
const loading = ref(false)
const inputText = ref('')

// reactive — 对象类型的响应式数据
const state = reactive({
  items: [],
  currentPage: 1,
})

// 生命周期钩子 — 组件挂载后执行
onMounted(async () => {
  loading.value = true  // ref 要用 .value
  const res = await api.get('/games')
  state.items = res.data.games  // reactive 直接用
  loading.value = false
})

// 方法
const submit = async () => {
  await api.post('/games', { name: inputText.value })
}
</script>
```

### ref vs reactive

```js
// ref — 用于基础类型（string, number, boolean）
const count = ref(0)
count.value++  // 必须通过 .value 访问

// reactive — 用于对象/数组
const state = reactive({ list: [], page: 1 })
state.page++  // 直接访问，不需要 .value
```

### Vue vs React（面试常问）

| 特性 | Vue 3 | React 18 |
|------|-------|----------|
| 模板 | HTML 模板 + 指令 | JSX（JS 里写 HTML） |
| 状态管理 | ref/reactive 自动追踪 | useState + 手动优化 |
| 双向绑定 | v-model 内置 | 需要手动实现 |
| 学习曲线 | 较平缓 | 较陡 |
| 生态 | 完整但较小 | 最大 |

### Vite 构建工具

本项目使用 Vite（见 `web/frontend/vite.config.js`）：

```js
// vite.config.js — 本项目实际配置
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    port: 3000,          // 前端开发服务器端口
    proxy: {
      '/api': {
        target: 'http://localhost:8000',  // 代理到后端
        changeOrigin: true,
      },
    },
  },
})
```

Vite 比 Webpack 快的原因：开发时用浏览器原生 ESM，按需编译，不打包全部文件。

---

## 4. 前后端交互

### axios 发请求

本项目的 axios 配置（`web/frontend/src/api.js`）：

```js
import axios from 'axios'

const api = axios.create({
  baseURL: '/api',       // 所有请求前缀加 /api
  timeout: 30000,        // 超时 30 秒（AI 调用可能较慢）
  headers: { 'Content-Type': 'application/json' },
})

// 响应拦截器 — 统一错误处理
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error.response?.data || error.message)
    return Promise.reject(error)
  }
)
```

使用方式：

```js
// GET
const res = await api.get('/games')

// POST
const res = await api.post('/games', { name: 'test', rounds: 5 })

// 带路径参数
const res = await api.get(`/games/${gameId}`)
```

### 跨域 CORS

浏览器安全策略：前端 `localhost:3000` 不能直接请求后端 `localhost:8000`。

**解决方案（两种，本项目都用了）**：

1. **开发环境 — Vite 代理**（推荐）：前端请求 `/api/xxx` -> Vite 转发到 `localhost:8000/api/xxx`
2. **后端 CORS 中间件**：后端允许指定源的跨域请求

### 异步轮询（AI 应用常用）

AI 推理通常耗时较长，常用轮询模式：

```js
// 1. 提交任务
const { data } = await api.post('/tasks', { prompt: '...' })
const taskId = data.task_id

// 2. 轮询结果
const pollResult = async () => {
  while (true) {
    const { data } = await api.get(`/tasks/${taskId}`)
    if (data.status === 'completed') return data.result
    if (data.status === 'failed') throw new Error(data.error)
    await new Promise(r => setTimeout(r, 2000))  // 每 2 秒查一次
  }
}
```

更好的方案：**WebSocket**（实时推送）或 **SSE**（Server-Sent Events，适合流式输出）。

---

## 5. AI 应用常见架构

### 典型 AI Web 应用技术栈

```
前端: Vue/React + axios/fetch
后端: FastAPI/Flask + Python AI 库
AI层: OpenAI API / 本地模型 (vLLM, Ollama)
数据: PostgreSQL + Redis(缓存) + 向量数据库
部署: Docker + Nginx
```

### RAG 系统架构（面试重点）

RAG = Retrieval Augmented Generation（检索增强生成）

```
用户提问
  |
  v
Query Embedding (嵌入模型, e.g. text-embedding-3-small)
  |
  v
向量数据库检索 (Chroma / Pinecone / Milvus / FAISS)
  |-- 返回 Top-K 相关文档片段
  v
Prompt 组装: 系统提示 + 检索到的上下文 + 用户问题
  |
  v
LLM 生成回答 (GPT-4 / Claude / 本地模型)
  |
  v
返回给用户
```

关键组件：
- **文档处理**：分块 (chunking)、清洗、元数据提取
- **嵌入模型**：将文本转为向量 (768/1536 维)
- **向量数据库**：存储和检索向量，支持相似度搜索 (cosine / L2)
- **重排序** (Reranker)：对检索结果二次排序提高精度

### Agent 平台架构

```
用户输入
  |
  v
Agent Controller（规划/决策循环）
  |-- 调用 Tool 1: 搜索引擎
  |-- 调用 Tool 2: 代码执行
  |-- 调用 Tool 3: 数据库查询
  |-- (本项目就是多 Agent 博弈系统)
  v
组合结果 -> 生成最终回答
```

核心概念：
- **ReAct 模式**：Reasoning + Acting，先思考再行动
- **Tool Use**：LLM 决定调用哪个工具
- **Memory**：短期（对话历史）+ 长期（向量数据库）
- **Multi-Agent**：多个 Agent 协作或博弈（本项目的 TradeWar）

---

## 6. 面试高频问题（10 题 + 简答）

### Q1: 前后端分离的优缺点？

**优点**：独立开发部署、前端可复用（Web/移动端共用 API）、职责清晰。
**缺点**：需要处理跨域、SEO 不友好（可用 SSR 解决）、多一层网络请求。

### Q2: FastAPI 的 async 有什么实际好处？

处理 I/O 密集任务（等待 LLM API 响应、数据库查询）时不阻塞其他请求。一个 worker 可以并发处理多个请求，适合 AI 应用中长时间等待 API 响应的场景。

### Q3: 什么是 CORS？为什么需要？

浏览器的同源策略禁止跨域请求。CORS (Cross-Origin Resource Sharing) 是后端通过 HTTP 头声明"允许哪些源访问我"。开发时前端 3000 端口访问后端 8000 端口就需要 CORS。

### Q4: Vue 的响应式原理？

Vue 3 使用 ES6 Proxy 拦截对象的 get/set 操作，自动追踪依赖并在数据变化时更新相关 DOM。Vue 2 用的是 `Object.defineProperty`（有局限性，不能检测属性添加/删除）。

### Q5: RAG 和 Fine-tuning 怎么选？

- **RAG**：数据经常更新、需要引用来源、不想重新训练模型 -> 选 RAG
- **Fine-tuning**：需要改变模型行为/风格、特定领域术语、格式要求严格 -> 选 Fine-tuning
- 实际中常**两者结合**

### Q6: 如何处理 LLM API 的流式响应 (Streaming)？

后端用 `StreamingResponse` + `async generator`，前端用 `EventSource` (SSE) 或 `fetch` + `ReadableStream` 逐块读取。这样用户能看到逐字输出，体验好。

```python
# FastAPI 流式响应
from fastapi.responses import StreamingResponse

@app.post("/chat")
async def chat(msg: Message):
    async def generate():
        async for chunk in llm.stream(msg.content):
            yield f"data: {chunk}\n\n"
    return StreamingResponse(generate(), media_type="text/event-stream")
```

### Q7: 向量数据库和传统数据库的区别？

传统数据库：精确匹配（SQL WHERE）。向量数据库：**语义相似度搜索**，将文本/图片编码为高维向量，通过余弦相似度等找到最相近的内容。适合 RAG 中的"检索"环节。

### Q8: 如何评估 RAG 系统的效果？

- **检索质量**：Recall@K、MRR (Mean Reciprocal Rank)
- **生成质量**：Faithfulness（是否基于检索内容）、Relevance（是否回答了问题）
- 工具：RAGAS 框架、人工评估
- 本项目的 `evaluation/` 目录就是做评估的

### Q9: AI 应用的后端需要考虑哪些特殊问题？

- **超时**：LLM 调用可能很慢，需要加大超时 + 异步处理
- **成本控制**：token 计量、缓存常见问题的回答
- **安全**：Prompt Injection 防护、输入过滤
- **并发**：限流 (rate limiting)、队列 (Celery/Redis)

### Q10: 解释一下你这个 TradeWar 项目的架构？

这是一个**多 Agent 博弈模拟系统**：
- `agents/` — 多个 AI Agent，使用 LLM 进行决策
- `prompts/` — Agent 的系统提示和策略
- `triggers/` — 触发条件和事件
- `web/frontend/` — Vue 3 前端，用 axios 调用后端 API
- `web/backend/` — FastAPI 后端，协调 Agent 交互
- 前端通过 Vite 代理（端口 3000 -> 8000）与后端通信

---

## 快速参考命令

```bash
# 启动后端
cd web/backend && uvicorn main:app --reload --port 8000

# 启动前端
cd web/frontend && npm install && npm run dev

# 访问
# 前端: http://localhost:3000
# API 文档: http://localhost:8000/docs
```
