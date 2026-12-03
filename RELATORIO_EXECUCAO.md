# Relatório de Execução — Gerador de Requisitos Funcionais com LLM

## 1. Identificação do projeto

**Linguagem:** Python  
**Provedor de LLM:** Google Gemini  
**SDK:** `google-genai`  
**Interface:** Terminal (CLI)

Aplicação local que utiliza um modelo de linguagem para identificar requisitos funcionais e sugerir funcionalidades complementares a partir de descrições textuais de projetos de software.

## 2. Evolução do projeto

### 2.1. Nível Básico

Foi desenvolvido o primeiro fluxo funcional, incluindo:

- Integração com a API do Google Gemini.
- Elaboração de um prompt para identificação e sugestão de requisitos funcionais.
- Separação dos resultados em requisitos identificados (RF) e sugestões (S).
- Organização do código em módulos e execução pelo terminal.

A implementação foi integrada à branch principal por meio de um Pull Request.

**Resultado:** aplicação funcional, capaz de receber descrições de projetos e gerar requisitos e sugestões.

### 2.2. Nível Intermediário

Foram aprimoradas as funcionalidades e os tratamentos já existentes:

- Aprimoramento do carregamento e da validação das configurações.
- Validação das entradas e respostas do modelo.
- Tratamento de erros de credencial, limite de requisições, comunicação, timeout e indisponibilidade.
- Configuração da chave de API e do modelo por variáveis de ambiente.
- Realização de simulações para verificar diferentes situações de falha.

**Resultado:** aplicação com validações e tratamento de falhas mais adequados, mantendo a organização estabelecida no nível Básico.

### 2.3. Nível Avançado

Ainda não concluído. Estão previstas a implementação de logs, a ampliação da configuração da API para incluir parâmetros de geração, a criação de testes automatizados sem chamadas reais e a validação da aplicação em um ambiente limpo.

## 3. Decisões técnicas

### Decisão 1 — Utilização do Google Gemini

**Decisão:** utilizar o Gemini por meio do SDK oficial `google-genai`.

**Alternativa:** outro provedor ou modelo local.

**Justificativa:** permite integrar um LLM à aplicação por meio de uma API, atendendo ao objetivo do projeto.

### Decisão 2 — Interface pelo terminal

**Decisão:** desenvolver uma aplicação local com interface CLI.

**Alternativa:** interface gráfica ou aplicação web.

**Justificativa:** reduz a complexidade e mantém o foco na integração com o LLM.

### Decisão 3 — Organização em módulos

**Decisão:** separar a execução, a comunicação com o Gemini e a geração de requisitos em módulos distintos.

**Alternativa:** concentrar a implementação em um único arquivo.

**Justificativa:** facilita a compreensão, a manutenção e a evolução do código.

### Decisão 4 — Separação dos resultados

**Decisão:** apresentar requisitos identificados e sugestões em categorias distintas, com identificadores próprios.

**Alternativa:** apresentar todos em uma única lista.

**Justificativa:** permite distinguir funcionalidades mencionadas ou implicadas na descrição de propostas complementares geradas pelo modelo.

## 4. Testes e verificações

Foram realizadas execuções com a API real, verificações locais e simulações de falhas.

| Teste | Entrada/situação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Geração de requisitos | Descrição válida de um projeto | Gerar requisitos e sugestões | Requisitos identificados e sugestões apresentados. |
| Interpretação de descrição vaga | Descrição com poucas informações | Produzir resultados coerentes com as informações disponíveis | Requisitos e sugestões apresentados de acordo com o contexto informado. |
| Validação de entrada vazia | Texto vazio ou contendo apenas espaços | Rejeitar a entrada e apresentar mensagem de erro | Entrada rejeitada e mensagem de erro exibida. |
| Validação de tipo de entrada | Valor `None` | Rejeitar a entrada inválida | Entrada rejeitada com `ValueError`. |
| Validação de configuração | Chave de API ausente | Informar que a credencial não foi configurada | Mensagem informando que a chave não foi configurada. |
| Tratamento de autenticação | Erro HTTP 401 simulado | Apresentar mensagem sobre credencial inválida | Mensagem sobre credencial inválida ou falta de autorização. |
| Tratamento de limite de requisições | Erro HTTP 429 simulado | Informar que o limite foi atingido | Mensagem informando o limite de requisições. |
| Tratamento de indisponibilidade | Erro HTTP 503 simulado | Informar indisponibilidade temporária | Mensagem de indisponibilidade do serviço. |
| Tratamento de falha de conexão | Erro de conexão simulado | Informar falha de comunicação | Mensagem de falha de comunicação com o Gemini. |
| Tratamento de timeout | Timeout simulado | Informar que o tempo limite foi excedido | Mensagem de tempo limite excedido. |
| Validação da resposta | Resposta vazia ou de tipo inesperado simulada | Rejeitar a resposta inválida | Resposta rejeitada com mensagem de erro. |
| Importação dos módulos | Sem credencial configurada | Permitir a importação sem inicializar a comunicação com a API | Módulos importados sem inicializar o cliente ou realizar requisições. |

As simulações utilizaram `unittest.mock`, sem chamadas reais ao Gemini. As verificações foram pontuais e não constituem uma suíte de testes automatizados, cuja implementação está prevista para o nível Avançado.

## 5. Dificuldades encontradas

Uma dificuldade foi compreender as exceções do SDK `google-genai` e distinguir erros da API de falhas de comunicação HTTP. Para identificá-los, foram analisadas a hierarquia das exceções e as informações disponíveis nas classes do SDK.

O tratamento foi organizado conforme os códigos de resposta da API e os tipos de falha de comunicação. Simulações permitiram verificar as mensagens correspondentes a cada situação.

Também foi necessário garantir que a ausência de credenciais não impedisse a importação dos módulos. Isso foi resolvido mantendo o carregamento da configuração e a criação do cliente sob demanda.

As dificuldades foram tratadas e não permanecem como problemas conhecidos nesta etapa.

## 6. Utilização de inteligência artificial no desenvolvimento

O ChatGPT foi utilizado como ferramenta de apoio no refinamento do prompt, na revisão da documentação e na elaboração de verificações e simulações para os testes manuais.

As sugestões foram analisadas e adaptadas durante o desenvolvimento, e as alterações foram verificadas no ambiente local.

O Google Gemini é o modelo utilizado pela própria aplicação para analisar as descrições dos projetos e gerar requisitos funcionais.

## 7. Reflexão sobre o desenvolvimento

O projeto permitiu desenvolver conhecimentos práticos sobre integração de LLMs em aplicações Python, elaboração de prompts, organização de código e tratamento de falhas em serviços externos.

Também ficou evidente a necessidade de avaliar as respostas geradas, pois um LLM pode apresentar inferências, omissões ou sugestões inadequadas.

Como aspecto a aprimorar, pretende-se aprofundar os conhecimentos sobre testes automatizados e registro de eventos durante o nível Avançado.