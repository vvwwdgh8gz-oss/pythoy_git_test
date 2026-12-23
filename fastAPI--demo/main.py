from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from openai import AsyncOpenAI
from typing import Optional

app = FastAPI(title="WeiWei's LLM API", version="1.0.0")

# 初始化客户端（这里以兼容 OpenAI 接口的服务为例）
# client = AsyncOpenAI(
#     api_key="sk-xxx",  # 替换为你的 API Key
#     base_url="https://api.openai.com/v1"  # 可替换为 DeepSeek/Ollama 等地址
# )

# client = AsyncOpenAI(
#     api_key="ollama",  # 本地不需要真实 key，随便填
#     base_url="http://localhost:11434/v1"
# )

import os

client = AsyncOpenAI(
    api_key="ollama",
    base_url=os.getenv("OLLAMA_BASE_URL", "http://host.docker.internal:11434/v1"),
    timeout=120,
)

# ---------- 请求体模型（Pydantic 自动校验） ----------
class ChatRequest(BaseModel):
    message: str = Field(..., description="用户输入的消息", min_length=1, max_length=4096)
    stream: bool = Field(False, description="是否启用流式输出")
    model: str = Field("qwen3-8b", description="模型名称")
    temperature: float = Field(0.7, ge=0, le=2, description="生成随机性")

# ---------- 非流式接口 ----------
@app.post("/chat")
async def chat(req: ChatRequest):
    try:
        response = await client.chat.completions.create(
            model=req.model,
            messages=[{"role": "user", "content": req.message}],
            temperature=req.temperature,
            stream=False
        )
        return {
            "reply": response.choices[0].message.content,
            "usage": response.usage.model_dump() if response.usage else None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------- 流式接口（SSE，逐字输出） ----------
@app.post("/chat/stream")
async def chat_stream(req: ChatRequest):
    async def generate():
        try:
            stream = await client.chat.completions.create(
                model=req.model,
                messages=[{"role": "user", "content": req.message}],
                temperature=req.temperature,
                stream=True
            )
            async for chunk in stream:
                delta = chunk.choices[0].delta.content
                if delta:
                    # SSE 格式：data: 内容\n\n
                    yield f"data: {delta}\n\n"
            yield "data: [DONE]\n\n"
        except Exception as e:
            yield f"data: ERROR: {str(e)}\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")