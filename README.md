# GameSeek

IA local para desenvolvimento de jogos, com foco inicial em **Luau (Roblox Studio)** e **HTML/CSS/JavaScript**.

## Requisitos
- Python 3.10+
- Ollama instalado e em execução
- Um modelo local instalado (por exemplo, o modelo Qwen selecionado no Ollama)

## Começar
```bash
python main.py
```

O GameSeek conversa com o Ollama pela API local em `http://localhost:11434`. O modelo padrão pode ser alterado pela variável de ambiente `GAMESEEK_MODEL`.

## Estrutura
- `main.py`: terminal interativo.
- `brain/prompts.py`: instruções e especialidades.
- `knowledge/luau/`: referências e notas de Luau.
- `knowledge/html/`: referências e notas de HTML.

> O GameSeek não treina um modelo do zero: ele usa um modelo local e o orienta com instruções e conhecimento especializado.
