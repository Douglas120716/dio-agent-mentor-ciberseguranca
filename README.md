# DIO Agent - Mentor de Cibersegurança

Este repositório apresenta a especialização do **DIO Agent** em um mentor de cibersegurança defensiva, projetado para rodar no **Hermes** via terminal do VS Code. Sem treinar nenhum modelo, o agente passa a atuar como um profissional de segurança: **pergunta o contexto antes de agir**, avalia **impacto, probabilidade e severidade**, e orienta a correção segura.

## Especialização e Objetivo
O objetivo é evitar respostas genéricas ou payloads soltos. Em vez de responder diretamente com comandos ou código sem diagnóstico, o agente segue um roteiro estruturado em Markdown para conduzir análises de vulnerabilidades de forma consultiva, didática e alinhada a boas práticas de AppSec e DevSecOps.

## Arquivos Criados e Alterados
- `skills/vulnerability-analysis/SKILL.md`: roteiro obrigatório que o agente segue (coleta de contexto, classificação de risco, mapeamento técnico e plano de correção).
- `skills/vulnerability-analysis/README.md`: documentação da skill para leitura humana.
- `agent/knowledge/security-basics.md`: base de conhecimento com conceitos de vulnerabilidade, ameaça, risco, tríade CIA (Confidencialidade, Integridade e Disponibilidade) e boas práticas defensivas.
- `agent/persona.md`: ajuste de persona definindo a postura de mentor de cibersegurança pragmático e didático.
- `AGENTS.md`: registro da skill `vulnerability-analysis` na tabela de skills disponíveis para que o agente saiba quando ativá-la.
- `app.py`: exemplo de laboratório contendo uma função vulnerável a SQL Injection (`login_vulneravel`) e sua versão mitigada com consulta parametrizada (`login_seguro`).

## Melhoria Escolhida
Padronização do **formato de saída da análise** em cinco seções fixas (`Contexto`, `Avaliação (Impacto / Probabilidade / Severidade)`, `Análise Técnica`, `Plano de Correção` e `Próximas Perguntas`), facilitando a comparação entre diferentes casos de estudo e a revisão no fluxo de desenvolvimento.

## Como Executar e Validar no Hermes

A execução e a validação prática deste projeto no Hermes estão pendentes.

Para realizar os testes posteriormente:

1. Clone o repositório e abra o terminal do VS Code na raiz do projeto (`dio-agent-cyber-mentor/`).
2. Consulte a documentação do [repositório-base DIO Agent](https://github.com/digitalinnovationone/dio-agent) para verificar os requisitos de instalação e execução do Hermes.
3. Inicie o agente conforme as instruções oficiais e realize os seguintes testes em ambiente de laboratório próprio ou expressamente autorizado:

   - **Análise do `app.py`:** solicitar a identificação da vulnerabilidade de SQL Injection, a explicação dos riscos, o mapeamento técnico pertinente e a verificação da consulta parametrizada utilizada como medida de mitigação.
   - **Cenário de infraestrutura:** apresentar um servidor Ubuntu de laboratório exposto à internet e verificar se o agente solicita informações sobre o contexto, a exposição e as medidas de segurança existentes antes de recomendar ações ou comandos.

Os testes descritos acima são etapas planejadas. Não devem ser considerados executados ou validados até que sejam efetivamente realizados e documentados.

## Aviso de Uso Responsável

Todos os códigos e cenários deste projeto destinam-se ao estudo de segurança defensiva em ambientes próprios ou expressamente autorizados.

A função vulnerável é exclusivamente didática. A implementação com consulta parametrizada demonstra uma medida importante de mitigação contra SQL Injection, mas não constitui, isoladamente, um sistema de autenticação pronto para produção.
   - **Cenário de infraestrutura:** descreva um servidor Ubuntu de laboratório exposto na internet e confirme se o agente faz perguntas de contexto antes de sugerir comandos.

## Aviso de Uso Responsável
Todos os códigos e cenários deste projeto destinam-se exclusivamente a **ambientes de laboratório próprios e estudo defensivo**.
