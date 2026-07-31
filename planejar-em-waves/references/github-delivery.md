# Entrega por GitHub e Pull Requests

Antes de executar, identificar a branch ativa, remoto e convenções do repositório; atualizar referências com segurança. A branch ativa é somente uma candidata. Registrar e informar a branch-base da wave. Se ela não for claramente uma branch de integração, confirmar a base com o usuário. Nunca assumir `main`, nunca usar uma branch temporária cegamente e nunca criar PR contra a própria branch.

Para cada ticket aprovado e desbloqueado, partir da branch-base atualizada, criar uma branch independente conforme o padrão do projeto (por exemplo, `feature/<ticket>-<descricao>`), preservar mudanças existentes e manter um único escopo coeso. Não usar force push, não apagar branches automaticamente e não incluir correções preexistentes não necessárias.

Antes do PR, revisar o diff, validar escopo e critérios de aceite, e executar os quality gates aplicáveis. O PR deve identificar ticket, contexto, objetivo, mudanças, decisões, itens fora do escopo, validações e comandos, riscos, limitações, migrations/schema/políticas/env vars, passos manuais, rollout/rollback, flags, observabilidade, evidência visual quando aplicável e checklist de revisão.

Após merge humano, verificar o merge, atualizar referências e a branch-base local, recalcular blockers e informar tickets desbloqueados. Não iniciar a próxima wave sem aprovação explícita.

