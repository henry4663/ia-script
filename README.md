# ZX Code AI — ZX Neural Engine

Assistente local para Roblox Luau, HTML, CSS e JavaScript. O projeto agora inclui um pequeno motor neural treinável desenvolvido em Python puro, sem bibliotecas externas.

## Como iniciar

Requisitos: Python 3.10+. O motor neural não exige Ollama nem PyTorch.

1. Atualize o repositório:
   ```bash
   git pull
   ```
2. Treine o motor neural uma vez:
   ```bash
   python train_neural.py
   ```
3. Inicie:
   ```bash
   python main.py
   ```

## Como funciona

- `brain/neural_data.py`: exemplos de frases e respostas de treinamento.
- `brain/neural_engine.py`: rede neural MLP pequena, com camada oculta tanh e saída softmax; treinamento por retropropagação.
- `train_neural.py`: treina e salva os pesos em `brain/zx_neural_model.json`.
- `brain/knowledge.py`: busca exemplos técnicos locais.
- `main.py`: usa primeiro o motor neural; perguntas que ele não reconhece podem seguir para o Ollama.

O motor atual aprende a classificar 15 intenções de programação e responder a dúvidas frequentes. Ele **não é ainda um grande modelo de linguagem generativo**: não inventa respostas novas como um LLM. A base está preparada para evoluirmos com mais dados, uma rede maior e treinamento de geração de texto.

## Ollama opcional

O Ollama continua como apoio para perguntas abertas. Para executar somente as respostas reconhecidas pelo motor neural, pare o Ollama; perguntas sem confiança suficiente avisarão que o serviço auxiliar não está disponível.
