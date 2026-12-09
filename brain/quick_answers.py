import re

# Respostas curtas para dúvidas frequentes. Só são usadas quando a pergunta
# combina claramente com um dos assuntos; pedidos de código vão para o Ollama.
QUICK_ANSWERS = [
    {
        "keys": ["script localscript modulescript", "diferença script localscript", "script ou localscript"],
        "answer": "No Roblox: Script roda no servidor; LocalScript roda no cliente do jogador; ModuleScript guarda código reutilizável que outros scripts carregam com require()."
    },
    {
        "keys": ["criar part", "criar uma part", "part no workspace"],
        "answer": "Para criar uma Part pelo Studio: Explorer > Workspace > + > Part. Para criar por código, use Instance.new('Part') e defina Parent = workspace."
    },
    {
        "keys": ["proximityprompt", "prompt de proximidade", "tecla e para interagir"],
        "answer": "ProximityPrompt é o objeto de interação por proximidade. Coloque-o dentro de uma Part ou Attachment e configure ActionText, ObjectText e HoldDuration."
    },
    {
        "keys": ["clickdetector", "clicar numa part", "detectar clique"],
        "answer": "ClickDetector detecta cliques em uma Part. Coloque o ClickDetector dentro da Part e conecte o evento MouseClick em um Script do servidor."
    },
    {
        "keys": ["leaderstats", "placar do jogador", "mostrar dinheiro no placar"],
        "answer": "leaderstats é uma pasta criada dentro do Player com esse nome exato. Valores como IntValue ou NumberValue dentro dela aparecem no placar padrão do Roblox."
    },
    {
        "keys": ["remoteevent", "comunicação cliente servidor", "cliente servidor"],
        "answer": "RemoteEvent permite comunicação entre cliente e servidor. O cliente usa FireServer; o servidor recebe com OnServerEvent. O servidor deve validar os dados antes de mudar dinheiro, itens ou progresso."
    },
    {
        "keys": ["datastore", "salvar dados", "salvar dinheiro"],
        "answer": "DataStoreService salva dados entre sessões. Use chamadas como GetAsync e UpdateAsync em Script do servidor, trate erros com pcall e teste com acesso à API habilitado."
    },
    {
        "keys": ["loop", "while true", "for loop"],
        "answer": "Em Luau, for é útil quando você sabe quantas repetições quer. while repete enquanto uma condição for verdadeira. Em loops contínuos, use task.wait() quando apropriado para não travar o jogo."
    },
    {
        "keys": ["function", "função em luau", "como criar função"],
        "answer": "Uma função agrupa instruções reutilizáveis. Exemplo: local function cumprimentar(nome) print('Olá, ' .. nome) end. Execute chamando cumprimentar('Jogador')."
    },
    {
        "keys": ["variavel", "variáveis luau", "local em luau"],
        "answer": "Em Luau, use local para declarar uma variável: local moedas = 10. Variáveis locais são preferíveis na maioria dos casos porque limitam o escopo e evitam globais acidentais."
    },
    {
        "keys": ["estrutura html", "html basico", "começar html"],
        "answer": "Uma página HTML básica usa <!doctype html>, <html>, <head> com meta charset e title, e <body> para o conteúdo visível. O JavaScript pode ser ligado com uma tag script."
    },
    {
        "keys": ["css", "estilizar html", "mudar cor html"],
        "answer": "CSS controla a aparência da página. Você pode criar um arquivo style.css e ligá-lo no head com <link rel='stylesheet' href='style.css'>. Depois selecione elementos por tag, classe ou ID."
    },
    {
        "keys": ["javascript clique", "evento click", "botao html"],
        "answer": "Para reagir ao clique de um botão, selecione-o no JavaScript e use addEventListener('click', () => { ... }). Isso mantém o comportamento separado da estrutura HTML."
    },
    {
        "keys": ["responsivo", "mobile", "celular html", "tela celular"],
        "answer": "Para adaptar a página ao celular, inclua <meta name='viewport' content='width=device-width, initial-scale=1'> e use CSS flexível, unidades relativas e media queries."
    },
    {
        "keys": ["localstorage", "guardar no navegador", "salvar no navegador"],
        "answer": "localStorage guarda pequenos valores no navegador entre visitas. Use localStorage.setItem('chave', 'valor') e localStorage.getItem('chave'). Não guarde senhas ou segredos nele."
    },
    {
        "keys": ["erro no console", "ver erro roblox", "output studio"],
        "answer": "No Roblox Studio, abra View > Output para ver erros e avisos. Leia a primeira linha vermelha e clique nela para localizar o script. Envie a mensagem completa para eu ajudar a corrigir."
    },
]


def find_quick_answer(question):
    normalized = re.sub(r"[^a-z0-9áéíóúãõâêôç ]", " ", question.lower())
    normalized = " ".join(normalized.split())
    best_answer = None
    best_score = 0

    for item in QUICK_ANSWERS:
        score = 0
        for key in item["keys"]:
            if key in normalized:
                score = max(score, len(key.split()) + 1)
        if score > best_score:
            best_score = score
            best_answer = item["answer"]

    # Exige uma correspondência clara para não responder fora do assunto.
    return best_answer if best_score >= 3 else None
