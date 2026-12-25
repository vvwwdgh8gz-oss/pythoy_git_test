import httpx            # ① 引入 HTTP 客户端库（Python 版的 curl）

OLLAMA_URL = "http://localhost:11434"       # ② 常量：全大写是命名习惯；OLLAMA_URL = "http://localhost:11434"：Ollama 默认在本地 11434 端口提供服务。
DEFAULT_MODEL = "qwen3-8b:latest"           # ③ 常量

# 构造发送给 Ollama 的请求体。
# "stream": False 表示不要流式输出，等全部生成完再返回；"think": False 是 Qwen3 等模型的特定参数，用于关闭深度思考过程，直接输出结果。
# ④ def 定义函数，和 W1 的 def cube(number) 一样，只是多了"类型注解"：
#    prompt: str        → 提示这是字符串（给人看的说明，不影响运行）
#    model: str = ...   → 默认参数：调用时不传就用默认值
#    temperature: float | None = None → "可以是小数，也可以不传（默认 None 表示空）"
#    -> str             → 返回值是字符串
def generate(prompt: str, model: str = DEFAULT_MODEL, temperature: float | int | None = None) -> str:
    payload = {"model": model, "prompt": prompt, "stream": False, "think": False}
    # ⑤ 一个字典dict，就是发给 Ollama 的请求内容;"stream": False → 等模型一次性答完再返回
    if temperature is not None:          # ⑥ 只有调用方传了温度（整体随机性）才加这个选项
        payload["options"] = {"temperature": temperature}           #  给字典新增一个键（W1 的 dict 赋值）
    resp = httpx.post(f"{OLLAMA_URL}/api/generate", json=payload, timeout=180)
    # ⑦ 发 POST 请求；json=payload 自动把字典转成 JSON；timeout=180 最多等 180 秒; f"..." 是 f-string，把 {OLLAMA_URL} 替换成变量值
    resp.raise_for_status()         # ⑧ HTTP 状态码不是 2xx（比如报错）就抛异常
    return resp.json()["response"]  # ⑨ .json() 把响应转成字典，取 "response" 键（模型回答）


if __name__ == "__main__":          # 被当作模块导入到其他py模块中，下面的代码不会被执行;# ⑩ 只有直接运行本文件时才执行下面；被 import 时不执行
    print(generate("用两句话解释什么是 Kubernetes"))         #    相当于给自己留的自测入口/
