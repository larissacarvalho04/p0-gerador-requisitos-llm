# Gerador de Requisitos Funcionais com LLM

Aplicação desenvolvida em Python que utiliza um Modelo de Linguagem de Grande Escala (LLM) para auxiliar na identificação e sugestão de requisitos funcionais a partir de descrições textuais de projetos de software.

## Objetivo

Explorar a utilização de um LLM por meio de uma aplicação simples, capaz de auxiliar na organização inicial dos requisitos funcionais de um sistema.

A aplicação recebe uma descrição textual do projeto e apresenta os resultados em duas categorias:

- **Requisitos identificados:** funcionalidades expressamente mencionadas ou diretamente implicadas na descrição.
- **Sugestões de requisitos:** funcionalidades complementares que podem ser consideradas pelo responsável pelo projeto.

As sugestões são preliminares e devem ser avaliadas antes de serem incorporadas à especificação do sistema.

O funcionamento ocorre em quatro etapas:

1. O usuário informa uma descrição do projeto pelo terminal.
2. A aplicação valida a entrada e prepara a solicitação.
3. A solicitação é enviada ao Google Gemini.
4. A resposta é apresentada ao usuário, separada nas duas categorias de requisitos.

## Problema

Durante o planejamento de um projeto de software, transformar uma descrição inicial em requisitos funcionais pode ser uma tarefa difícil. Além de identificar as funcionalidades mencionadas, é necessário interpretar o contexto e considerar outras funcionalidades que podem ser relevantes para a solução.

## Público-alvo

A aplicação é destinada principalmente a estudantes de desenvolvimento de software e pessoas que estão iniciando o planejamento de um projeto e precisam de apoio na identificação de requisitos funcionais.

## Justificativa para o uso de LLM

A identificação de requisitos funcionais envolve interpretar descrições em linguagem natural, compreender o contexto de um projeto e reconhecer funcionalidades que podem estar implícitas no texto.

O uso de um Modelo de Linguagem de Grande Escala (LLM) permite realizar essa interpretação e gerar sugestões contextualizadas. Uma abordagem baseada apenas em regras fixas teria maior dificuldade para lidar com diferentes descrições, contextos e formas de expressar as funcionalidades.

## Tecnologias utilizadas

- Python 3.10.12
- Google Gemini
- `google-genai` 2.33.0
- `python-dotenv` 1.2.4
- `unittest` e `unittest.mock` para testes automatizados
- Git e GitHub

## Pré-requisitos

- Python 3.10 ou superior.
- Git.
- Chave de API do Google Gemini.
- Conexão com a internet para comunicação com a API.

O projeto foi desenvolvido e testado com Python 3.10.12.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/larissacarvalho04/p0-gerador-requisitos-llm.git
```

Acesse a pasta:

```bash
cd p0-gerador-requisitos-llm
```

Crie e ative um ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Configuração

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env.example` como referência.

Configure as seguintes variáveis:

```env
GEMINI_API_KEY=sua_chave_aqui
GEMINI_MODEL=gemini-3.5-flash
```

Substitua `sua_chave_aqui` por uma chave de API válida do Google Gemini.

O modelo pode ser configurado pela variável `GEMINI_MODEL`.

O limite máximo de tokens da resposta também pode ser configurado opcionalmente pela variável `GEMINI_MAX_OUTPUT_TOKENS`.

Exemplo:

```env
GEMINI_MAX_OUTPUT_TOKENS=8192
```

Caso essa variável não seja definida, a aplicação utiliza a configuração padrão do modelo.

**Importante:** o arquivo `.env` contém informações privadas e não deve ser enviado ao GitHub. O projeto já possui regras no `.gitignore` para evitar seu versionamento.

Para obter uma chave de API, acesse o [Google AI Studio](https://aistudio.google.com/) e gere uma chave para utilizar a API do Gemini.

A documentação oficial de integração está disponível no [Google Gen AI SDK](https://googleapis.github.io/python-genai/).

## Execução

Com o ambiente virtual ativado e as variáveis configuradas, execute:

```bash
python -m src.main
```

Informe uma descrição do projeto de software quando solicitada.

A aplicação validará a entrada, enviará a solicitação ao Gemini e apresentará os requisitos funcionais identificados e as sugestões complementares.

## Exemplo de utilização

**Entrada:**

```text
Sistema de gerenciamento de uma biblioteca. O sistema deve permitir
o cadastro de livros e usuários, a consulta ao catálogo de livros
disponíveis, o registro de empréstimos e devoluções e a consulta
aos empréstimos ativos de cada usuário.
```

**Saída ilustrativa:**

```text
REQUISITOS IDENTIFICADOS

RF01 - Cadastrar livros.
RF02 - Cadastrar usuários.
RF03 - Consultar o catálogo de livros disponíveis.
RF04 - Registrar empréstimos de livros.
RF05 - Registrar devoluções de livros.
RF06 - Consultar os empréstimos ativos de cada usuário.

SUGESTÕES DE REQUISITOS

S01 - Permitir a renovação de empréstimos.
S02 - Notificar usuários sobre a proximidade do vencimento dos empréstimos.
S03 - Permitir a consulta ao histórico de empréstimos.
```

A saída é ilustrativa. Os resultados podem variar conforme a descrição fornecida e a resposta gerada pelo modelo.

## Tratamento de erros

A aplicação possui validações e mensagens específicas para situações como:

- Descrição vazia ou inválida.
- Chave de API não configurada.
- Credencial inválida ou sem autorização.
- Limite de requisições atingido.
- Falhas de comunicação com a API.
- Tempo limite de requisição excedido.
- Indisponibilidade temporária do serviço.
- Resposta vazia ou inválida do modelo.

## Logs

A aplicação registra informações sobre o funcionamento da comunicação com o Google Gemini, incluindo o início e a conclusão das solicitações e a ocorrência de erros.

Os registros são armazenados automaticamente no arquivo `app.log`, criado na raiz do projeto durante a execução.

Os logs não armazenam a chave da API, a descrição do projeto ou o conteúdo das respostas geradas.

O arquivo `app.log` está incluído no `.gitignore` e não deve ser enviado ao GitHub.

## Testes e verificações

A aplicação possui testes automatizados desenvolvidos com `unittest` e `unittest.mock`, sem necessidade de chamadas reais à API do Google Gemini durante sua execução.

Atualmente, são 16 testes automatizados, distribuídos em dois arquivos:

- `test_config.py`: verifica o carregamento e a validação das configurações.
- `test_gemini_client.py`: verifica a geração de respostas, o tratamento de erros da API e as situações de falha na comunicação.

Para executar os testes:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Além dos testes automatizados, foram realizadas chamadas reais ao Gemini para verificar o funcionamento da aplicação.

Também foi realizada uma validação em ambiente virtual limpo, com instalação das dependências pelo `requirements.txt`, execução dos testes automatizados e execução da aplicação.

Os cenários verificados e seus resultados estão registrados no arquivo `RELATORIO_EXECUCAO.md`.

## Estrutura do projeto

```text
p0-gerador-requisitos-llm/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── gemini_client.py
│   └── requirements_generator.py
├── tests/
│   ├── test_config.py
│   └── test_gemini_client.py
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── RELATORIO_EXECUCAO.md
```

## Limitações

- A aplicação depende de conexão com a internet e de uma chave de API válida.
- Os resultados são gerados por um LLM e podem apresentar omissões, inferências ou sugestões inadequadas.
- Os requisitos gerados não substituem a análise e a validação realizadas pelo responsável pelo projeto.
- A aplicação não armazena as descrições ou os resultados gerados.

## Demonstração

Vídeo de demonstração do projeto, publicado no YouTube como não listado.

**Link:** https://youtu.be/_PMYLzABmRE?si=OUjBALx9v8_YB68O

## Status do projeto

Projeto desenvolvido no percurso P0 — Primeiro fluxo com LLM.

Níveis Básico, Intermediário e Avançado concluídos.