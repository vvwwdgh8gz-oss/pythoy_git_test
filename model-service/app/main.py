import httpx        # ① 引入 HTTP 客户端库（Python 版的 curl）
from fastapi import FastAPI, HTTPException          # ① 导入 FastAPI 的类和异常
from pydantic import BaseModel, Field               # ② 导入数据模型工具

from app.ollama_client import OLLAMA_URL, DEFAULT_MODEL, generate       # ③ 导入自己写的app.ollama_client模块

app = FastAPI(title="Local Model Service -- wei", version="0.1")        # ④ 创建"应用对象"，接口都挂它上面

# 接下来是两个类，作用是"声明数据长什么样
class ChatRequest(BaseModel):               # 请求格式 = 客户端发给我们的 JSON 必须长这样
    prompt: str = Field(..., min_length=1, description="发给模型的提示词")
    # ↑ 必须是字符串；Field(...) 里 ... 表示"必填"，min_length=1 表示不能是空字符串
    model: str = DEFAULT_MODEL              # 可选，不传默认 qwen3-8b
    temperature: float | int | None = Field(default=None, ge=0, le=2)           # 可选，0 ≤ 值 ≤ 2，不传是 None


class ChatResponse(BaseModel):              # 响应格式 = 我们回给客户端的 JSON
    answer: str
    model: str

# 然后是接口。装饰器 @app.get(...) 只需要会"读"：意思就是"当有人访问这个路径时，调用下面这个函数"：
@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/models")
def list_models():
    try:
        resp = httpx.get(f"{OLLAMA_URL}/api/tags", timeout=5)           # 调 Ollama 的"列模型"接口
        resp.raise_for_status()
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=f"ollama unreachable: {e}")         # 转成 502 错误返回
    return {"models": [m["name"] for m in resp.json()["models"]]}
    #                     ↑ 列表推导式（W2 新东西）：等价于下面 W1 写法：
    #                       names = []
    #                       for m in resp.json()["models"]:
    #                           names.append(m["name"])


@app.post("/chat", response_model=ChatResponse)     # POST 接口；response_model 表示返回值要符合 ChatResponse
def chat(req: ChatRequest):
    try:        # 客户端发来的 JSON → FastAPI 自动变成 ChatRequest 对象传给 req，不符合规则自动回 422
        answer = generate(req.prompt, model=req.model, temperature=req.temperature)
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=f"ollama error: {e}")
    # ↑ 这就是你上次看到 502 + "ollama error: Connection refused" 的来源：Ollama 没启动，这里接住了错误
    return ChatResponse(answer=answer, model=req.model)         # 组装响应