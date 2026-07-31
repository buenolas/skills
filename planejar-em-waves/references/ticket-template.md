# Modelo de ticket

Preencher somente o que for aplicável.

```markdown
## <ID> — <título imperativo e específico>

- **Complexidade:** <pontos ou estimativa>; avaliar divisão acima de ~5 pontos.
- **Wave sugerida:** <número e motivo>.
- **blockedBy:** [<IDs>] | `[]`.
- **Contexto e problema:** <por que existe>.
- **Objetivo e valor:** <resultado concreto>.
- **Escopo:** <incluído>.
- **Fora do escopo:** <limites explícitos>.
- **Comportamento e regras de negócio:** <resultado esperado>.
- **Decisões confirmadas e áreas afetadas:** <módulos, arquivos, serviços, funções>.
- **Contratos e dados:** <API, banco, migration, schema, políticas, permissões>.
- **Critérios de aceite:** <verificáveis>.
- **Testes e validação:** <cenários e comandos reais>.
- **Riscos e controles:** <segurança, LGPD, acessibilidade, i18n, observabilidade, flag/kill switch, rollout e rollback>.
```

Manter cada ticket com valor concreto e um PR coeso. Usar cerca de 400 linhas alteradas como referência de revisão, não como limite absoluto; avaliar separadamente arquivos gerados, lockfiles, snapshots e migrations extensas.

