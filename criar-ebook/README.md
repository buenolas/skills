# Criar E-book Premium

Skill para transformar conhecimento em um e-book premium completo, acionável e pronto para publicação — da estratégia editorial ao PDF final.

> Este README é uma orientação para pessoas. Para o fluxo que o agente deve seguir, consulte [`SKILL.md`](SKILL.md).

## Ativação

Use `$criar-ebook` quando precisar planejar, escrever, revisar, diagramar ou produzir um e-book ou infoproduto. A skill também cobre capa, elementos didáticos, copy de vendas, PDF e handoff para Canva ou flipbook.

## O que entrega

- briefing estratégico com avatar, dor, promessa, transformação e posicionamento;
- arquitetura editorial e planejamento página a página;
- manuscrito completo, com exercícios, checklists, exemplos e resumos;
- direção visual, capa e sistema de estilos;
- fonte editável, PDF revisado e ativos visuais, conforme o escopo;
- copy de vendas e orientações para Canva ou flipbook, quando solicitadas.

## Fluxo principal

1. Definir tema, nicho, público, transformação, idioma, formato e pacote desejado.
2. Ler integralmente [`references/manual-estrategico.md`](references/manual-estrategico.md), que é a fonte normativa do produto.
3. Arquitetar a oferta antes de redigir.
4. Planejar a estrutura — normalmente 35–50 páginas — e os ativos didáticos.
5. Pesquisar fatos atuais ou sensíveis e redigir em blocos claros e navegáveis.
6. Definir a direção visual e gerar a capa com `imagegen` antes da diagramação.
7. Produzir a fonte editável e o PDF, usando as skills específicas de documentos e PDF quando acionadas.
8. Revisar conteúdo, layout, links, paginação, acessibilidade, referências e abertura dos arquivos.
9. Preparar Canva ou flipbook somente quando fizerem parte do escopo.

## Padrões editoriais

- O autor padrão é **Lucas Bueno**, salvo instrução posterior em contrário.
- A entrega deve sair sem placeholders, comentários editoriais ou instruções de bastidor.
- Não inventar biografia, credenciais, resultados, depoimentos ou referências.
- Em temas sensíveis, usar fontes confiáveis, evitar garantias e incluir aviso legal adequado.
- A capa gerada deve ser a capa real do PDF, com texto legível e sem marcas de terceiros.

## Arquivos da skill

- [`SKILL.md`](SKILL.md): fluxo operacional e critérios de qualidade.
- [`references/manual-estrategico.md`](references/manual-estrategico.md): manual editorial que deve ser lido antes do planejamento ou produção.
- [`agents/openai.yaml`](agents/openai.yaml): nome e prompt exibidos na interface.

## Critério de conclusão

Só declarar o e-book concluído depois de criar e verificar os artefatos correspondentes. A entrega deve resumir premissas, decisões editoriais, arquivos gerados e qualquer etapa externa ainda pendente.
