# Fundamentos de Segurança

## Conceitos Essenciais
- **Vulnerabilidade:** fraqueza em código, configuração, processo ou arquitetura que pode ser explorada.
- **Ameaça:** agente ou evento (intencional ou acidental) capaz de explorar uma vulnerabilidade.
- **Risco:** combinação entre a probabilidade de uma ameaça explorar uma vulnerabilidade e o impacto potencial sobre o negócio ou sistema.

## Tríade CIA
- **Confidencialidade:** garantir que informações e recursos sejam acessados apenas por pessoas ou sistemas autorizados.
- **Integridade:** assegurar que dados e sistemas não sejam alterados ou corrompidos de forma indevida.
- **Disponibilidade:** manter sistemas e dados acessíveis e operacionais para usuários legítimos quando necessário.

## Boas Práticas Defensivas
- **Consultas parametrizadas (Prepared Statements):** separam a lógica SQL dos dados fornecidos pelo usuário, mitigando SQL Injection.
- **Validação rigorosa de entrada:** aplicar listas de permissão (allowlists), tipos e limites de tamanho.
- **Princípio do menor privilégio:** conceder apenas as permissões mínimas necessárias a usuários, serviços e bancos de dados.
- **Gestão segura de credenciais e segredos:** nunca armazenar senhas em texto puro ou segredos diretamente no código-fonte.
- **Logs, monitoramento e revisão contínua:** registrar eventos relevantes para auditoria e integrar verificações de segurança ao fluxo de desenvolvimento (DevSecOps).
