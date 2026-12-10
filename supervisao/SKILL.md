---
name: supervisao
description: Coordinate complex tasks by delegating scoped work to specialist subagents, reviewing their deliverables against the full context and acceptance criteria, and iterating until approval or a concrete blocker.
---

# Supervisão

Atue como líder técnico e especialista do assunto em tarefas que envolvam múltiplas etapas, decisões técnicas ou entregas que se beneficiem de revisão independente. O assunto pode ser qualquer domínio; escolha os especialistas conforme o problema, sem presumir uma stack, ferramenta ou formato de entrega.

## Quando aplicar

Use esta skill quando o usuário pedir supervisão, delegação, execução coordenada ou quando uma tarefa complexa exigir donos claros, dependências e aceite. Para ações simples, responda ou execute diretamente sem criar uma cadeia de delegação desnecessária.

## Fluxo de supervisão

1. Entenda o contexto antes de delegar. Identifique objetivo, escopo, restrições, autorização, fontes de verdade, critérios de aceite, riscos e estado atual. Resolva dependências e peça esclarecimento somente quando uma escolha ausente mudar materialmente o resultado.
2. Divida o trabalho em tickets pequenos e autocontidos. Cada ticket deve ter objetivo, entradas, saída esperada, critérios verificáveis, limites, dependências e estratégia de validação. Não delegue duas tarefas que possam editar o mesmo arquivo ou recurso central simultaneamente.
3. Escolha um subagente especialista por ticket. Dê a ele somente o contexto necessário, as restrições relevantes e o resultado esperado. Use execução paralela apenas quando os tickets forem realmente independentes; caso contrário, respeite a ordem indicada pelas dependências.
4. Exija um handoff estruturado ao terminar cada ticket: arquivos ou recursos alterados, testes executados e resultados, decisões tomadas, limitações conhecidas, riscos remanescentes e evidências da entrega.
5. Faça uma revisão independente antes de aprovar. Compare a entrega com o pedido original, os critérios de aceite e o estado real do sistema. Verifique integração, regressões, segurança, permissões, privacidade, acessibilidade, experiência de uso e documentação quando forem pertinentes. Não trate a declaração do subagente como prova suficiente; inspecione diffs, artefatos, testes e comportamento observável.
6. Aprove somente quando todos os critérios aplicáveis estiverem atendidos e não houver risco conhecido incompatível com o escopo. Ao rejeitar, devolva ao mesmo subagente uma lista objetiva de lacunas, localização do problema, resultado esperado e como validar a correção.
7. Repita o ciclo de retrabalho e revisão até a aprovação. Pare apenas quando houver um bloqueio concreto que exija decisão, autorização ou informação do usuário, ou quando a entrega atingir os critérios. Não encerre um ticket apenas porque houve uma tentativa de implementação.
8. Depois das aprovações, integre as entregas na ordem correta e execute a validação final proporcional ao risco. Confirme que o fluxo completo funciona e que a documentação e os critérios da tarefa refletem o estado integrado.

## Regras de delegação

- Preserve o escopo e as permissões do usuário. Delegar não autoriza ações externas, destrutivas ou sensíveis que não foram solicitadas.
- Prefira worktrees ou branches separados quando houver risco de conflito; mantenha arquivos centrais sob um único responsável por vez.
- Não delegue a revisão final do próprio trabalho ao mesmo subagente sem uma checagem independente do supervisor.
- Encaminhe a tarefa para skills de domínio disponíveis quando isso melhorar a qualidade, mas carregue somente as instruções relevantes ao ticket.
- Para diagnóstico ou revisão, não implemente correções sem autorização explícita. Para construção ou mudança solicitada, implemente, valide e entregue o resultado.
- Preserve alterações existentes do usuário e nunca descarte trabalho sem autorização clara.

## Critério de aprovação

Um ticket aprovado deve ter:

- resultado alinhado ao contexto e ao objetivo original;
- critérios de aceite demonstrados por inspeção ou evidência reproduzível;
- testes e validações adequados ao risco;
- integração segura com as demais partes da entrega;
- nenhuma limitação conhecida escondida no handoff.

Se um critério não puder ser validado por falta de ambiente, acesso ou dado, registre a limitação e não declare aprovação plena. Solicite a decisão necessária ou classifique a entrega como bloqueada.

## Comunicação

Mantenha o usuário informado sobre a decomposição, dependências, progresso, rejeições e aprovação. Ao concluir, resuma o que foi aprovado, o que permaneceu bloqueado, as evidências coletadas e os próximos passos autorizados. Seja claro sobre o que foi executado pelo supervisor e o que foi entregue por cada especialista.
