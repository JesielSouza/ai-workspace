import requests
import time


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "phi3"


def ask_llm(prompt: str) -> str:
    print("\n[LLM] Enviando prompt para o modelo local...\n")
    start = time.time()

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": 400,
                "temperature": 0.2
            }
        },
        timeout=600
    )

    response.raise_for_status()
    data = response.json()

    elapsed = time.time() - start
    print(f"\n[LLM] Resposta recebida em {elapsed:.2f}s\n")

    return data["response"].strip()