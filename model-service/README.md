# Local Model Service

基于 **Ollama + FastAPI** 的本地大模型服务（v0.1）：调用本地 qwen3-8b 提供 HTTP 对话接口。
（AI 学习计划第 2 周交付物）

## 功能

- `GET /health` —— 健康检查
- `GET /models` —— 列出本地 Ollama 已安装模型
- `POST /chat` —— 对话生成，支持切换模型与 temperature
- 自动交互式 API 文档：启动后访问 http://localhost:8000/docs

## 目录结构

```
model-service/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 入口与路由
│   └── ollama_client.py     # Ollama /api/generate 封装
├── docs/notes/
│   └── llm-intro.md         # LLM 概念笔记 + temperature 实验记录
├── experiments/
│   └── temp_experiment.py   # 不同 temperature 输出对比实验
├── requirements.txt
└── README.md
```

## 环境要求

- macOS（Apple Silicon），Python 3.12（虚拟环境 `~/Downloads/ai-infra/.venv`）
- Ollama 已安装并启动，已安装 `qwen3-8b:latest` 模型

## 快速开始

```bash
# 1. 启动 Ollama 并确认模型就绪
open -a Ollama
curl -s http://localhost:11434/api/tags | jq -r '.models[].name'

# 2. 激活虚拟环境并安装依赖（首次）
source ~/Downloads/ai-infra/.venv/bin/activate
cd ~/Downloads/ai-infra/model-service
uv pip install -r requirements.txt

# 3. 启动服务
uvicorn app.main:app --reload
```

启动后：服务地址 http://localhost:8000 ，交互文档 http://localhost:8000/docs

## 接口说明

### GET /health

```bash
curl -s http://localhost:8000/health
# {"status":"ok"}
```

### GET /models

```bash
curl -s http://localhost:8000/models
# {"models":["bge-m3:latest","qwen3-8b:latest","freehuntx/qwen3-coder:14b"]}
```

### POST /chat

请求体（JSON）：

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `prompt` | string | 是 | 提示词，不能为空 |
| `model` | string | 否 | 模型名，默认 `qwen3-8b:latest` |
| `temperature` | float | 否 | 采样温度，范围 0–2，不传用 Ollama 默认值 |

响应：

```json
{"answer": "模型的回答文本", "model": "qwen3-8b:latest"}
```

```bash
curl -s -X POST http://localhost:8000/chat \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "Python 里列表和元组的区别是什么？用三点回答"}'
```

错误格式：

- 请求参数不合法 → `422`
- Ollama 未启动或调用失败 → `502`，如 `{"detail": "ollama error: [Errno 61] Connection refused"}`

## 实验记录

`experiments/temp_experiment.py` 对比 temperature = 0.0 / 0.3 / 0.7 / 1.2 / 1.8 / 2.0 下的输出差异，
结果与结论见 `docs/notes/llm-intro.md` 末尾的实验记录。

## 已知限制

- 仅本地使用：无鉴权、无限流
- 依赖本机运行中的 Ollama 服务（11434 端口）
- 仅非流式输出（暂未实现 StreamingResponse / SSE）

## 后续计划

- W3：接入 bge-m3 embedding + ChromaDB，构建 mini-RAG
- 可选增强：`/chat` 流式输出
