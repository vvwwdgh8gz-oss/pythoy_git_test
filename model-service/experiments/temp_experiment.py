import httpx

PROMPT = "用一句话描写杭州的秋天"

for temp in (0.0, 0.3, 0.7, 1.2, 1.8, 2.0):
    print(f"\n=== temperature={temp} ===")
    for _ in range(3):
        r = httpx.post(
            "http://localhost:8000/chat",
            json={"prompt": PROMPT, "temperature": temp},
            timeout=180,
        )
        answer = r.json()["answer"].strip().replace("\n", " ")
        print("-", answer[:100])