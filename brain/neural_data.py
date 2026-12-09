INTENTS = [
  {
    "intent": "roblox_script_types",
    "answer": "No Roblox: Script roda no servidor; LocalScript roda no cliente do jogador; ModuleScript guarda código reutilizável que outros scripts carregam com require().",
    "examples": [
      "qual a diferença entre script e localscript",
      "quando usar modulescript no roblox",
      "script ou localscript qual eu uso",
      "me explica os tipos de script do studio",
      "onde roda um localscript",
      "o que é um module script",
      "diferença script servidor cliente",
      "qual script controla a interface do jogador"
    ]
  },
  {
    "intent": "create_part",
    "answer": "Para criar uma Part pelo Studio: Explorer > Workspace > + > Part. Por código, use Instance.new('Part'), configure as propriedades e defina Parent = workspace.",
    "examples": [
      "como criar uma part",
      "cria uma peça no workspace",
      "como fazer bloco por script",
      "quero gerar uma peça no roblox",
      "como adicionar uma part pelo codigo",
      "como criar um cubo no studio",
      "instanciar uma peça luau",
      "fazer uma part aparecer no mapa"
    ]
  },
  {
    "intent": "proximity_prompt",
    "answer": "ProximityPrompt é um objeto de interação por proximidade. Coloque-o dentro de uma Part ou Attachment e configure ActionText, ObjectText e HoldDuration.",
    "examples": [
      "como usar proximityprompt",
      "quero uma tecla e para interagir",
      "como criar prompt de proximidade",
      "fazer jogador apertar e perto da porta",
      "interação por proximidade roblox",
      "prompt em uma peça",
      "como abrir porta com proximity prompt",
      "detectar interação perto de objeto"
    ]
  },
  {
    "intent": "click_detector",
    "answer": "ClickDetector detecta cliques em uma Part. Coloque o ClickDetector dentro da Part e conecte o evento MouseClick em um Script do servidor.",
    "examples": [
      "como usar clickdetector",
      "detectar clique numa part",
      "quero clicar em um bloco",
      "como fazer peça clicavel",
      "evento mouseclick roblox",
      "clicar em objeto do mapa",
      "como detectar clique do jogador",
      "click detector no studio"
    ]
  },
  {
    "intent": "leaderstats",
    "answer": "leaderstats é uma pasta criada dentro do Player com esse nome exato. Valores como IntValue ou NumberValue dentro dela aparecem no placar padrão do Roblox.",
    "examples": [
      "o que é leaderstats",
      "como mostrar dinheiro no placar",
      "criar leaderboard no roblox",
      "mostrar moedas do jogador",
      "placar de dinheiro",
      "como criar estatistica do player",
      "leaderstats luau exemplo",
      "quero um contador no placar"
    ]
  },
  {
    "intent": "remote_event",
    "answer": "RemoteEvent permite comunicação entre cliente e servidor. O cliente usa FireServer; o servidor recebe com OnServerEvent. O servidor deve validar os dados antes de alterar dinheiro, itens ou progresso.",
    "examples": [
      "o que é remoteevent",
      "como comunicar cliente e servidor",
      "usar fireserver no roblox",
      "como o localscript fala com script",
      "evento remoto luau",
      "onserverevent como funciona",
      "mandar informação para o servidor",
      "remote event explicado"
    ]
  },
  {
    "intent": "datastore",
    "answer": "DataStoreService salva dados entre sessões. Use GetAsync e UpdateAsync em Script do servidor, trate erros com pcall e teste com acesso à API habilitado nas configurações do jogo.",
    "examples": [
      "como salvar dados no roblox",
      "usar datastore service",
      "salvar dinheiro do jogador",
      "como guardar moedas quando sair",
      "getasync e updateasync",
      "persistir progresso do player",
      "sistema de save roblox",
      "datastore explicado"
    ]
  },
  {
    "intent": "loops",
    "answer": "Em Luau, for é útil quando você sabe quantas repetições quer. while repete enquanto uma condição for verdadeira. Em loops contínuos, use task.wait() quando apropriado para não travar o jogo.",
    "examples": [
      "como funciona loop em luau",
      "o que é while true",
      "me explica for loop",
      "repetir uma ação várias vezes",
      "como fazer loop no roblox",
      "diferença while e for",
      "task wait em loop",
      "como parar um loop"
    ]
  },
  {
    "intent": "functions",
    "answer": "Uma função agrupa instruções reutilizáveis. Exemplo: local function cumprimentar(nome) print('Olá, ' .. nome) end. Execute chamando cumprimentar('Jogador').",
    "examples": [
      "como criar função em luau",
      "o que é function",
      "me explica funções",
      "como chamar uma função",
      "para que serve local function",
      "função com parametro roblox",
      "return em função",
      "como reutilizar código luau"
    ]
  },
  {
    "intent": "variables",
    "answer": "Em Luau, use local para declarar uma variável: local moedas = 10. Variáveis locais são preferíveis na maioria dos casos porque limitam o escopo e evitam globais acidentais.",
    "examples": [
      "como criar variavel luau",
      "o que significa local",
      "me explica variáveis",
      "declarar uma variável no roblox",
      "como guardar um numero",
      "variavel local e global",
      "tipos de variaveis luau",
      "como mudar valor de uma variavel"
    ]
  },
  {
    "intent": "html_basics",
    "answer": "Uma página HTML básica usa <!doctype html>, <html>, <head> com meta charset e title, e <body> para o conteúdo visível. O JavaScript pode ser ligado com uma tag script.",
    "examples": [
      "como começar um arquivo html",
      "estrutura html básica",
      "o que é html",
      "criar primeira página web",
      "para que serve head e body",
      "como montar documento html",
      "doctype html explicado",
      "estrutura de uma pagina"
    ]
  },
  {
    "intent": "css_basics",
    "answer": "CSS controla a aparência da página. Crie um arquivo style.css e ligue-o no head com <link rel='stylesheet' href='style.css'>. Depois selecione elementos por tag, classe ou ID.",
    "examples": [
      "como estilizar html com css",
      "mudar cor de fundo css",
      "o que é css",
      "como conectar arquivo css",
      "seletor classe e id",
      "centralizar elemento com css",
      "alterar fonte da página",
      "para que serve stylesheet"
    ]
  },
  {
    "intent": "javascript_events",
    "answer": "Para reagir ao clique de um botão, selecione-o no JavaScript e use addEventListener('click', () => { ... }). Isso mantém o comportamento separado da estrutura HTML.",
    "examples": [
      "como fazer botão funcionar javascript",
      "evento de clique no html",
      "add event listener click",
      "detectar clique de botão",
      "javascript quando clicar",
      "como ligar botão ao js",
      "onclick ou addeventlistener",
      "botão html com ação"
    ]
  },
  {
    "intent": "responsive_mobile",
    "answer": "Para adaptar a página ao celular, inclua <meta name='viewport' content='width=device-width, initial-scale=1'> e use CSS flexível, unidades relativas e media queries.",
    "examples": [
      "como deixar site responsivo",
      "adaptar html para celular",
      "layout mobile css",
      "minha página não cabe no celular",
      "media query explicado",
      "fazer interface funcionar no telefone",
      "viewport html para que serve",
      "css para telas pequenas"
    ]
  },
  {
    "intent": "local_storage",
    "answer": "localStorage guarda pequenos valores no navegador entre visitas. Use localStorage.setItem('chave', 'valor') e localStorage.getItem('chave'). Não guarde senhas ou segredos nele.",
    "examples": [
      "como salvar dados no navegador",
      "o que é localstorage",
      "guardar nome no site",
      "salvar configuração javascript",
      "recuperar valor do local storage",
      "armazenamento local web",
      "manter dados depois de fechar navegador",
      "setitem getitem"
    ]
  },
  {
    "intent": "debug_output",
    "answer": "No Roblox Studio, abra View > Output para ver erros e avisos. Leia a primeira linha vermelha e clique nela para localizar o script. Envie a mensagem completa para ajudar a corrigir.",
    "examples": [
      "onde vejo erro no roblox studio",
      "como abrir output",
      "meu script deu erro vermelho",
      "como descobrir erro no luau",
      "ver console do studio",
      "debug de script roblox",
      "mensagem de erro output",
      "como encontrar linha com problema"
    ]
  }
]
