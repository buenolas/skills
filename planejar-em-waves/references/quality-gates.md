# Quality gates, risco e operação

Descobrir os comandos reais do projeto em vez de inventá-los. Quando aplicável, executar formatação, lint, typecheck, testes unitários, integração e end-to-end, build, pre-commit, migrations/schema, análise de segurança, validação visual e acessibilidade. Validar também os critérios de aceite e regras de negócio.

Para mudanças financeiras, de autorização/autenticação, banco, tenants ou dados sensíveis, avaliar precisão e arredondamento, idempotência, concorrência, timezone, RLS/políticas, permissões, auditoria, LGPD, compatibilidade de dados e integrações, migração e reversão, e recuperação de falha.

Para funcionalidade de risco, incluir na própria entrega os controles aplicáveis: feature flag ou kill switch, logs estruturados, métricas, auditoria, alertas, rollout gradual, rollback, compatibilidade temporária e validação pós-liberação. Não criar tickets separados para esses controles quando forem inseparáveis da funcionalidade.
