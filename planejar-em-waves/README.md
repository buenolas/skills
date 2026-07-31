# Planejar em Waves

Skill para decompor mudanças de software em tickets autocontidos, dependências explícitas e waves executáveis com segurança.

> Este README é uma orientação para pessoas. Para o fluxo que o agente deve seguir, consulte [`SKILL.md`](SKILL.md).

## Ativação

Use `$planejar-em-waves` antes de codificar uma funcionalidade, correção ou mudança ampla; ao mapear dependências, trabalho paralelo, PRs, CI e desbloqueios; ou quando for necessário replanejar após alteração material de escopo.

## Modos

- `planejar`: modo padrão; inspeciona o projeto, cria tickets, grafo e waves e aguarda aprovação.
- `executar-wave`: executa somente a wave aprovada explicitamente.
- `acompanhar-entrega`: acompanha tickets, branches, PRs, CI, revisões, merges e desbloqueios sem fazer merge.
- `replanejar`: atualiza tickets, blockers e waves quando escopo, arquitetura ou dependências mudam materialmente.

## Fluxo principal

1. Ler a solicitação e as instruções reais do repositório, incluindo `AGENTS.md` quando existir.
2. Inspecionar arquitetura, arquivos relevantes, estado do Git, regras de negócio e comandos de validação.
3. Criar tickets pequenos, coesos, verificáveis e revisáveis.
4. Preencher o [`modelo de ticket`](references/ticket-template.md) e construir `blockedBy` explícitos.
5. Verificar ciclos e agrupar apenas tickets realmente independentes em waves.
6. Propor quality gates, riscos, observabilidade, rollout, rollback e branch-base.
7. Apresentar o plano e pedir aprovação antes de qualquer execução.

## Guardrails de execução

- Não modificar código nem criar branches, commits, pushes ou PRs no modo `planejar`.
- Confirmar que cada ticket da wave está desbloqueado antes de começar.
- Consultar [`github-delivery.md`](references/github-delivery.md) antes de ações Git remotas.
- Implementar somente o escopo aprovado e interromper para replanejar se ele crescer materialmente.
- Rodar os comandos reais de validação e separar falhas preexistentes de regressões.
- Nunca fazer merge automaticamente, usar force push ou apagar branches.

## Referências incluídas

- [`ticket-template.md`](references/ticket-template.md): campos e formato dos tickets.
- [`dependency-graph.md`](references/dependency-graph.md): grafo, `blockedBy` e agrupamento em waves.
- [`quality-gates.md`](references/quality-gates.md): risco, validação, rollout e operação.
- [`github-delivery.md`](references/github-delivery.md): branches, PRs e entrega remota.

## Saída esperada

Um plano aprovado deve mostrar inspeção, premissas, dúvidas bloqueantes, tickets, dependências, waves, conflitos, riscos, rollout/rollback, quality gates, branch-base provável e próxima ação. Durante a execução, o relatório deve incluir alterações, validações, falhas, PRs, blockers e próximos desbloqueios.
