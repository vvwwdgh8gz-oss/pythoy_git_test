import httpx

OLLAMA_URL = "http://localhost:11434"
DEFAULT_MODEL = "qwen3-8b:latest"


def generate(prompt: str, model: str = DEFAULT_MODEL, temperature: float | None = None) -> str:
    payload = {"model": model, "prompt": prompt, "stream": False, "think": False}
    if temperature is not None:
        payload["options"] = {"temperature": temperature}
    resp = httpx.post(f"{OLLAMA_URL}/api/generate", json=payload, timeout=180)
    resp.raise_for_status()
    return resp.json()["response"]


if __name__ == "__main__":
    print(generate("用两句话解释什么是 Kubernetes"))
