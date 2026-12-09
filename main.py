import json
import os
import urllib.error
import urllib.request

from brain.prompts import SYSTEM_PROMPT
from brain.knowledge import build_knowledge_context
from brain.quick_answers import find_quick_answer

OLLAMA_URL = os.getenv("GAMESEEK_OLLAMA_URL", "http://localhost:11434/api/chat")
MODEL = os.getenv("GAMESEEK_MODEL", "qwen3.5:4b")
NUM_CTX = int(os.getenv("GAMESEEK_NUM_CTX", "4096"))
NUM_PREDICT = int(os.getenv("GAMESEEK_NUM_PREDICT", "700"))


def ask_ollama(messages):
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": True,
        "options": {"num_ctx": NUM_CTX, "num_predict": NUM_PREDICT},
    }
    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            print("\nZX Code AI > ", end="", flush=True)
            answer_parts = []
            for line in response:
                if not line.strip():
                    continue
                chunk = json.loads(line.decode("utf-8"))
                piece = chunk.get("message", {}).get("content", "")
                if piece:
                    print(piece, end="", flush=True)
                    answer_parts.append(piece)
                if chunk.get("done"):
                    break
            print("\n")
            return "".join(answer_parts)
    except urllib.error.URLError as exc:
        raise RuntimeError(
            "Não consegui acessar o Ollama. Verifique se ele está aberto "
            "e se o modelo foi baixado."
        ) from exc


def main():
    print("\n=== ZX Code AI ===")
    print("Assistente local para Roblox Luau, HTML, CSS e JavaScript.")
    print(f"Modelo: {MODEL} | contexto: {NUM_CTX} | limite de saída: {NUM_PREDICT}")
    print("15 respostas rápidas ativadas. Digite /sair para encerrar.\n")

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

        quick_answer = find_quick_answer(prompt)
        if quick_answer:
            print("\nZX Code AI [resposta rápida] > " + quick_answer + "\n")
            continue

        context = build_knowledge_context(prompt, limit=3)
        user_content = prompt
        if context:
            user_content += "\n\n" + context

        messages.append({"role": "user", "content": user_content})
        try:
            answer = ask_ollama(messages)
            messages.append({"role": "assistant", "content": answer})
            if len(messages) > 9:
                messages = [messages[0]] + messages[-8:]
        except (RuntimeError, KeyError, json.JSONDecodeError) as exc:
            print(f"\nErro: {exc}\n")
            messages.pop()


if __name__ == "__main__":
    main()
