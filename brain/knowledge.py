import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "knowledge"
FILES = (
    ROOT / "luau" / "examples.json",
    ROOT / "html" / "examples.json",
    ROOT / "css" / "examples.json",
)


def find_examples(question, limit=3):
    words = {
        word for word in re.findall(r"[a-zA-ZÀ-ÿ0-9_]+", question.lower())
        if len(word) > 2
    }
    matches = []
    for file_path in FILES:
        if not file_path.exists():
            continue
        try:
            examples = json.loads(file_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for item in examples:
            searchable = " ".join((
                item.get("title", ""),
                item.get("category", ""),
                item.get("description", ""),
                item.get("tags", ""),
            )).lower()
            score = sum(1 for word in words if word in searchable)
            if score:
                matches.append((score, item))
    matches.sort(key=lambda pair: pair[0], reverse=True)
    return [item for _, item in matches[:limit]]


def build_knowledge_context(question, limit=3):
    examples = find_examples(question, limit=limit)
    if not examples:
        return ""
    sections = ["EXEMPLOS LOCAIS RELEVANTES (use como referência, adapte ao pedido):"]
    for item in examples:
        sections.append(
            f"\n[{item.get('id', 'EX')}] {item.get('title', 'Exemplo')}\n"
            f"Descrição: {item.get('description', '')}\n"
            f"Local: {item.get('placement', 'Arquivo HTML/CSS ou local indicado')}\n"
            f"Código:\n{item.get('code', '')}"
        )
    return "\n".join(sections)
