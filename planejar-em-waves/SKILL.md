---
name: planejar-em-waves
description: Planejar e coordenar entregas de software em tickets autocontidos, dependências explícitas e waves de execução. Use para decompor funcionalidades, correções ou mudanças amplas antes de codificar; criar grafos de dependência; identificar trabalho paralelo; executar somente uma wave aprovada; acompanhar PRs, CI e desbloqueios; ou replanejar após mudanças de escopo. Por padrão, apenas planeje e aguarde aprovação explícita antes de modificar código, criar branches, commits, pushes ou Pull Requests.
---

# Planejar em Waves

## Princípios

- Ler integralmente a solicitação e as instruções do repositório, incluindo `AGENTS.md`, antes de propor trabalho.
- Combinar este processo genérico com a arquitetura, convenções, documentação e comandos reais do projeto. Não incorporar regras de um projeto específico nesta skill.
- Tratar `planejar` como o modo padrão. Não modificar código nem criar artefatos Git nesse modo.
- Pedir aprovação explícita antes de `executar-wave` e antes de iniciar qualquer nova wave. Nunca fazer merge automaticamente.
- Registrar premissas seguras; perguntar somente o que muda materialmente escopo, arquitetura, dependências ou resultado.

## Escolher o modo

1. Usar `planejar` quando o usuário não indicar outro modo: inspecionar, decompor, criar o grafo e apresentar o plano para aprovação.
2. Usar `executar-wave` somente para a wave explicitamente aprovada.
3. Usar `acompanhar-entrega` para conferir tickets, PRs, CI, revisões, merges e desbloqueios, sem fazer merge.
4. Usar `replanejar` se o escopo, uma dependência, a arquitetura ou o tamanho do ticket mudar materialmente; explicar a alteração e solicitar nova aprovação quando necessário.

## Planejar

1. Inspecionar o projeto, os arquivos relevantes, estado do Git quando aplicável, arquitetura, módulos, regras de negócio e comandos de validação.
2. Criar tickets pequenos, coesos, verificáveis e revisáveis. Incluir testes, migrations, schema, políticas e tipos no ticket da funcionalidade quando forem uma única unidade de trabalho. Não criar tickets artificiais de testes ou “foundation”.
3. Para cada ticket, preencher somente os campos aplicáveis do [modelo de ticket](references/ticket-template.md).
4. Construir um `blockedBy` explícito e verificar ciclos conforme [grafo e waves](references/dependency-graph.md). Não iniciar ticket bloqueado.
5. Agrupar em waves apenas tickets realmente independentes, considerando contratos, banco e arquivos compartilhados. Um ticket pode ser liberado assim que todos os seus blockers específicos forem mergeados.
6. Propor quality gates, riscos, observabilidade, rollout e rollback proporcionais ao risco. Consultar [quality gates](references/quality-gates.md).
7. Apresentar resumo, inspeção, premissas, dúvidas bloqueantes, tickets, dependências, waves, conflitos, riscos, rollout/rollback, quality gates, branch-base provável e a próxima ação; pedir aprovação.

Use uma representação visual do grafo somente quando ela melhorar a compreensão.

## Executar uma wave aprovada

1. Confirmar a wave aprovada e que cada ticket está desbloqueado.
2. Consultar [entrega por GitHub](references/github-delivery.md) antes de qualquer ação Git remota.
3. Implementar somente o escopo de cada ticket, preservando trabalho não relacionado. Interromper e replanejar se o ticket exceder materialmente o planejado.
4. Executar os comandos reais de validação do projeto e validar os critérios de aceite; distinguir falhas preexistentes de regressões introduzidas.
5. Quando houver GitHub disponível, criar uma branch e um PR revisável por ticket contra a branch-base registrada. Não usar force push, não apagar branches e não abrir PR contra a própria branch.
6. Informar wave, branch-base, tickets, branches, alterações, validações, falhas, PRs, blockers, próximos desbloqueios e riscos; confirmar que não houve merge automático.

Se o usuário pedir múltiplos agentes e estiverem disponíveis, delegar apenas tickets independentes e autocontidos em branches ou worktrees isolados. Cada agente deve validar seu ticket e reportar ao coordenador; o coordenador não implementa, não inicia tickets bloqueados e não faz merge.

## Acompanhar e replanejar

- Em `acompanhar-entrega`, conferir estado de PR, CI e revisão; diferenciar falhas de execuções canceladas ou substituídas; conferir merges, atualizar referências, recalcular `blockedBy` e informar os tickets liberados. Solicitar aprovação antes de nova execução.
- Em `replanejar`, atualizar tickets, blockers e waves; explicar a causa, conflitos e impacto. Pedir nova aprovação se a alteração for material.

