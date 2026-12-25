import httpx        # ① 引入 HTTP 客户端库（Python 版的 curl）
from fastapi import FastAPI, HTTPException          # ① 导入 FastAPI 的类和异常
from pydantic import BaseModel, Field               # ② 导入数据模型工具

from app.ollama_client import OLLAMA_URL, DEFAULT_MODEL, generate       # ③ 导入自己写的app.ollama_client模块

app = FastAPI(title="Local Model Service -- wei", version="0.1")        # ④ 创建"应用对象"，接口都挂它上面


class ChatRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="发给模型的提示词")
    model: str = DEFAULT_MODEL
    temperature: float |int | None = Field(default=None, ge=0, le=2)


class ChatResponse(BaseModel):
    answer: str
    model: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/models")
def list_models():
    try:
        resp = httpx.get(f"{OLLAMA_URL}/api/tags", timeout=5)
        resp.raise_for_status()
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=f"ollama unreachable: {e}")
    return {"models": [m["name"] for m in resp.json()["models"]]}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        answer = generate(req.prompt, model=req.model, temperature=req.temperature)
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=f"ollama error: {e}")
    return ChatResponse(answer=answer, model=req.model)