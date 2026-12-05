# Relatório de Execução — Gerador de Requisitos Funcionais com LLM

## 1. Identificação do projeto

- **Linguagem:** Python 3.10.12
- **Provedor de LLM:** Google Gemini
- **SDK:** `google-genai`
- **Interface:** Terminal (CLI)

Aplicação local que utiliza um modelo de linguagem para identificar requisitos funcionais e sugerir funcionalidades complementares a partir de descrições textuais de projetos de software.

## 2. Evolução do projeto

### 2.1. Nível Básico

Foi desenvolvido o primeiro fluxo funcional, incluindo:

- Integração com a API do Google Gemini.
- Elaboração de um prompt para identificação e sugestão de requisitos funcionais.
- Separação dos resultados em requisitos identificados (RF) e sugestões (S).
- Organização do código em módulos e execução pelo terminal.

**Resultado:** aplicação funcional, capaz de receber descrições de projetos e gerar requisitos e sugestões.

### 2.2. Nível Intermediário

Foram implementadas melhorias nas funcionalidades e nos tratamentos existentes:

- Aprimoramento do carregamento e da validação das configurações.
- Validação das entradas e respostas do modelo.
- Tratamento de erros de credencial, limite de requisições, comunicação, timeout e indisponibilidade.
- Configuração da chave de API e do modelo por variáveis de ambiente.
- Simulações para verificar diferentes situações de falha.

**Resultado:** aplicação com validações e tratamento de erros mais adequados.

### 2.3. Nível Avançado

Foram implementadas melhorias para ampliar a confiabilidade e o acompanhamento da aplicação:

- Implementação de logs para registrar eventos e falhas em `app.log`.
- Inclusão de configuração opcional para limitar a quantidade máxima de tokens da resposta.
- Criação de 16 testes automatizados com `unittest` e `unittest.mock`.
- Atualização das dependências com versões específicas no `requirements.txt`.
- Validação da instalação e execução em um ambiente virtual limpo.

**Resultado:** aplicação com logs, configuração adicional, testes automatizados e funcionamento verificado em ambiente limpo.

## 3. Decisões técnicas

**Decisão 1 — Utilização do Google Gemini**

**Decisão:** utilizar o Gemini por meio do SDK oficial `google-genai`.

**Justificativa:** permite integrar um LLM à aplicação por meio de uma API, atendendo ao objetivo do projeto.

**Alternativa considerada:** utilização do LLM institucional disponibilizado para a atividade.

**Decisão 2 — Interface pelo terminal**

**Decisão:** desenvolver uma aplicação local com interface CLI.

**Justificativa:** reduz a complexidade e mantém o foco na integração com o LLM, atendendo à proposta de desenvolver uma aplicação simples.

**Alternativa considerada:** desenvolver uma interface gráfica para interação com o usuário.

**Decisão 3 — Organização em módulos**

**Decisão:** separar a execução, a comunicação com o Gemini e a geração de requisitos em módulos distintos.

**Justificativa:** facilita a compreensão, a manutenção e a evolução do código.

**Alternativa considerada:** implementação de toda a lógica em um único arquivo.

**Decisão 4 — Testes automatizados e logs**

**Decisão:** utilizar `unittest` e `unittest.mock` para os testes e o módulo `logging` para registrar eventos da aplicação.

**Justificativa:** os testes permitem verificar diferentes comportamentos sem depender de chamadas reais à API, enquanto os logs auxiliam no acompanhamento da execução e na identificação de falhas.

**Alternativa considerada:** realização apenas de testes manuais e acompanhamento da execução pelo terminal.

## 4. Testes e verificações

Foram realizadas chamadas reais à API, verificações locais, simulações e testes automatizados.

| Teste | Entrada/situação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Geração de requisitos | Descrição válida de um projeto | Gerar requisitos e sugestões | Requisitos identificados e sugestões apresentados. |
| Interpretação de descrição vaga | Descrição com poucas informações | Produzir resultados coerentes com o contexto | Requisitos e sugestões apresentados. |
| Validação de entrada | Texto vazio ou valor `None` | Rejeitar a entrada inválida | Entrada rejeitada com mensagem de erro. |
| Validação de configuração | Chave de API ausente ou parâmetro inválido | Informar o problema de configuração | Configuração inválida rejeitada. |
| Tratamento de autenticação | Erros HTTP 401 e 403 simulados | Informar problema de credencial | Mensagem correspondente apresentada. |
| Tratamento de limite de requisições | Erro HTTP 429 simulado | Informar que o limite foi atingido | Mensagem correspondente apresentada. |
| Tratamento de indisponibilidade | Erro HTTP 503 simulado | Informar indisponibilidade temporária | Mensagem correspondente apresentada. |
| Tratamento de comunicação | Falha de conexão e timeout simulados | Informar falha de comunicação ou tempo limite | Mensagens correspondentes apresentadas. |
| Validação da resposta | Resposta vazia ou inválida simulada | Rejeitar a resposta inválida | Resposta rejeitada com mensagem de erro. |
| Testes automatizados | Execução da suíte com `unittest` | Aprovar os testes implementados | 16 testes executados com sucesso. |
| Verificação dos logs | Execução da aplicação e ocorrência de erros | Registrar eventos sem expor informações sensíveis | Registros gerados em `app.log`, sem conteúdo da descrição, resposta ou chave de API. |
| Ambiente limpo | Instalação das dependências e execução em novo ambiente virtual | Instalar e executar a aplicação corretamente | Dependências instaladas, testes aprovados e aplicação executada com sucesso. |

Os testes automatizados estão organizados em dois arquivos:

- `test_config.py`: contém 5 testes para o carregamento e a validação das configurações.
- `test_gemini_client.py`: contém 11 testes para a geração de respostas e o tratamento de erros da API e de comunicação.

As simulações utilizam `unittest.mock`, sem chamadas reais ao Gemini. Para executar os testes, utiliza-se:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## 5. Dificuldades encontradas

Uma dificuldade foi compreender as exceções do SDK `google-genai` e distinguir erros da API de falhas de comunicação HTTP. Para isso, foram analisadas as exceções disponíveis e organizados os tratamentos conforme os códigos de resposta e os tipos de falha.

Também foi necessário garantir que a ausência de credenciais não impedisse a importação dos módulos. Isso foi resolvido mantendo o carregamento das configurações e a criação do cliente sob demanda.

Durante o nível Avançado, foi necessário compreender a utilização de simulações para testar os diferentes comportamentos da comunicação com a API sem realizar requisições reais.

As dificuldades técnicas foram tratadas durante o desenvolvimento. Entretanto, permanece uma limitação relacionada à interpretação do modelo: funcionalidades convencionais que não foram expressamente descritas podem ser classificadas como inferências. Essa limitação foi identificada durante as verificações e é considerada na avaliação dos resultados gerados.

## 6. Utilização de inteligência artificial no desenvolvimento

O ChatGPT foi utilizado como ferramenta de apoio no refinamento do prompt, na revisão da documentação e no apoio à elaboração de verificações e simulações para os testes manuais e à revisão dos testes automatizados.

As sugestões foram analisadas e adaptadas durante o desenvolvimento, e as alterações foram verificadas no ambiente local.

O Google Gemini é o modelo utilizado pela própria aplicação para analisar as descrições dos projetos e gerar requisitos funcionais.

## 7. Reflexão sobre o desenvolvimento

O projeto permitiu desenvolver conhecimentos práticos sobre integração de LLMs em aplicações Python, elaboração de prompts, organização de código, tratamento de falhas e testes automatizados.

Também ficou evidente a necessidade de avaliar as respostas geradas pelo modelo, pois um LLM pode apresentar inferências, omissões ou sugestões inadequadas. Durante as verificações, observou-se que funcionalidades convencionais não expressamente descritas podem ser classificadas pelo modelo como inferências. Por isso, os resultados precisam ser analisados pelo responsável pelo projeto antes de serem incorporados à especificação.

A experiência demonstrou que desenvolver uma aplicação com LLM não envolve apenas integrar uma API, mas também considerar validações, segurança, testes e avaliação crítica dos resultados.