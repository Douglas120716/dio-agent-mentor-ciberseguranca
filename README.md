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

## Como Executar no Hermes
1. Clone este repositório e abra o terminal do VS Code **na raiz da pasta do projeto** (`dio-agent-cyber-mentor/`).
   *(Importante: abrir o terminal em outro diretório impede que o Hermes encontre os arquivos `AGENTS.md`, `agent/` e `skills/`.)*
2. Siga as instruções de instalação do Hermes indicadas na documentação oficial do repositório base (`https://github.com/digitalinnovationone/dio-agent`).
3. Inicie o Hermes na raiz do projeto e teste os cenários:
   - **Análise do `app.py`:** peça ao agente para identificar a falha de SQL Injection, explicar a exploração, citar a técnica aplicável do MITRE ATT&CK e validar a versão parametrizada.
   - **Cenário de infraestrutura:** descreva um servidor Ubuntu de laboratório exposto na internet e confirme se o agente faz perguntas de contexto antes de sugerir comandos.

## Aviso de Uso Responsável
Todos os códigos e cenários deste projeto destinam-se exclusivamente a **ambientes de laboratório próprios e estudo defensivo**.
