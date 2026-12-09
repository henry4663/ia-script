import json
import os
import urllib.error
import urllib.request

from brain.prompts import SYSTEM_PROMPT

OLLAMA_URL = os.getenv("GAMESEEK_OLLAMA_URL", "http://localhost:11434/api/chat")
MODEL = os.getenv("GAMESEEK_MODEL", "qwen3.5:4b")


def ask_ollama(messages):
    payload = {"model": MODEL, "messages": messages, "stream": False}
    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            data = json.loads(response.read().decode("utf-8"))
            return data["message"]["content"]
    except urllib.error.URLError as exc:
        raise RuntimeError(
            "Não consegui acessar o Ollama. Verifique se ele está instalado "
            "e aberto, e se o modelo foi baixado."
        ) from exc


def main():
    print("\n=== GameSeek ===")
    print("IA local para Luau (Roblox) e HTML.")
    print(f"Modelo: {MODEL}")
    print("Digite /sair para encerrar.\n")

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    while True:
        try:
            prompt = input("Você > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAté mais!")
            break

        if prompt.lower() in {"/sair", "/exit", "sair"}:
            print("Até mais!")
            break
        if not prompt:
            continue

        messages.append({"role": "user", "content": prompt})
        try:
            answer = ask_ollama(messages)
            print(f"\nGameSeek > {answer}\n")
            messages.append({"role": "assistant", "content": answer})
        except (RuntimeError, KeyError, json.JSONDecodeError) as exc:
            print(f"\nErro: {exc}\n")
            messages.pop()


if __name__ == "__main__":
    main()
