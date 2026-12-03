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

- Python
- Google Gemini
- SDK `google-genai`
- `python-dotenv`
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

**Importante:** o arquivo `.env` contém informações privadas e não deve ser enviado ao GitHub. O projeto já possui regras no `.gitignore` para evitar seu versionamento.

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

## Testes e verificações

Durante o desenvolvimento do nível Intermediário, foram realizadas verificações manuais e simulações de falhas para avaliar o comportamento da aplicação em situações de sucesso e erro.

**Teste real:** o funcionamento principal foi verificado com chamadas reais ao Google Gemini, utilizando uma chave de API válida.

Para reproduzir essa verificação, configure o arquivo `.env` e execute a aplicação conforme as instruções da seção Execução.

Também foram realizadas verificações locais de entrada vazia, entrada com tipo inválido e ausência de credencial.

**Testes simulados:** os erros de autenticação, limite de requisições, indisponibilidade do serviço, falha de comunicação, timeout e respostas inesperadas foram simulados utilizando recursos do Python, sem realizar chamadas reais ao Gemini.

Os cenários verificados e seus resultados estão registrados no arquivo `RELATORIO_EXECUCAO.md`.

**Observação:** as verificações realizadas nesta etapa não constituem uma suíte de testes automatizados. As simulações foram executadas pontualmente durante o desenvolvimento. A implementação de testes automatizados estruturados está prevista para o nível Avançado.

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
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── RELATORIO_EXECUCAO.md
```

A pasta `tests/` está reservada para a organização dos testes automatizados previstos para o nível Avançado.

## Limitações

- A aplicação depende de conexão com a internet e de uma chave de API válida.
- Os resultados são gerados por um LLM e podem apresentar omissões, inferências ou sugestões inadequadas.
- Os requisitos gerados não substituem a análise e a validação realizadas pelo responsável pelo projeto.
- A aplicação não armazena as descrições ou os resultados gerados.

## Demonstração

O link para o vídeo de demonstração será incluído na entrega final do projeto.

## Status do projeto

Projeto desenvolvido no percurso P0 — Primeiro fluxo com LLM.

Níveis Básico e Intermediário concluídos. Nível Avançado em desenvolvimento.