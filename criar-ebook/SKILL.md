---
name: criar-ebook
description: Criar e-books premium completos, acionáveis e visualmente consistentes, da estratégia ao arquivo final, incluindo avatar, promessa, título, sumário, redação, elementos didáticos, direção de arte, capa, páginas legais, copy de vendas, PDF e handoff para Canva ou flipbook. Usar quando o usuário disser “quero criar um ebook”, pedir para planejar, escrever, diagramar, revisar ou produzir um e-book/infoproduto, ou quiser transformar conhecimento em um e-book de alto valor percebido.
---

# Criar e-book premium

## Regra central

Ler integralmente [manual-estrategico.md](references/manual-estrategico.md) antes de planejar ou produzir o e-book. Tratar o manual como fonte normativa e este arquivo como fluxo operacional.

Conduzir o leitor do ponto A (dor específica) ao ponto B (transformação verificável). Priorizar utilidade, clareza e valor percebido; não inflar páginas com repetição ou conteúdo genérico.

## Padrão de publicação Lucas Bueno

Salvo instrução expressa e posterior de Lucas Bueno, todo e-book deve ser finalizado para publicação imediata:

- creditar **Lucas Bueno** como autor na capa e no expediente;
- nunca incluir campos entre colchetes, marcadores, textos de exemplo, instruções de personalização, comentários editoriais ou sugestões ao autor dentro do e-book;
- não inserir CTA, página de vendas, biografia expansível ou próximo degrau da oferta no miolo sem pedido explícito;
- quando não houver biografia fornecida, usar apenas o nome do autor ou omitir a seção “Sobre o autor”; nunca inventar biografia;
- entregar o PDF como peça final de leitura e publicação. Fonte editável, copy de vendas e handoff só entram no pacote quando solicitados.

## Definir o escopo

Ao receber “quero criar um ebook” ou pedido equivalente:

1. Identificar tema, nicho, público, dor, transformação desejada, nível de conhecimento do leitor, idioma e formato final. Definir Lucas Bueno como autor.
2. Perguntar apenas por informações que alterem materialmente o produto. Se o usuário preferir velocidade ou não responder, declarar premissas razoáveis e avançar.
3. Confirmar se o usuário quer:
   - apenas estratégia e roteiro;
   - manuscrito completo;
   - pacote editorial com fonte editável e PDF;
   - pacote comercial com copy de vendas;
   - handoff para Canva e/ou flipbook.
4. Para saúde, finanças, direito ou outros temas sensíveis, pesquisar fontes atuais e confiáveis, evitar garantias e incluir aviso legal adequado. Nunca inventar credenciais, resultados, depoimentos ou referências.

## Arquitetar a oferta antes do texto

Entregar um briefing editorial conciso com:

- nicho e subnicho;
- título e subtítulo;
- promessa central específica e plausível;
- avatar, contexto, dores, desejos e objeções;
- ponto A, ponto B e mecanismo de transformação;
- diferencial e posicionamento premium;
- tom de voz;
- chamada para ação e próximo degrau da oferta, quando aplicável.

Produzir também uma primeira versão da copy da página de vendas quando o escopo incluir comercialização: headline, subheadline, problema, mecanismo, benefícios, conteúdo, objeções, oferta, CTA, garantia apenas se fornecida pelo usuário e FAQ.

## Planejar 35–50 páginas

Usar 35–50 páginas como alvo editorial para o produto premium, salvo pedido diferente ou quando a substância não justificar esse volume. Planejar página a página antes da redação e estimar a extensão por seção.

Incluir, conforme aplicável:

1. capa;
2. folha de rosto e expediente;
3. direitos reservados e aviso legal;
4. isenção de responsabilidade para nichos sensíveis;
5. sumário;
6. introdução que alinhe expectativas e reforce a promessa;
7. capítulos em progressão lógica;
8. checklists, exercícios, quadros, exemplos e resumos;
9. plano de ação final;
10. conclusão;
11. expediente com Lucas Bueno como autor, quando aplicável.

Para cada capítulo, definir objetivo, mudança esperada no leitor, tópicos, exemplo, ação prática e ativo didático. Marcar explicitamente a posição de infográficos, diagramas, tabelas, caixas de reflexão e checklists.

## Pesquisar e redigir

Pesquisar antes de afirmar fatos atuais, técnicos ou sensíveis. Preferir fontes primárias e registrar referências. Distinguir fato, recomendação e opinião.

Redigir em blocos navegáveis, com títulos informativos, parágrafos curtos, exemplos concretos e transições naturais. Ensinar o “porquê”, o “como” e a aplicação. Eliminar clichês, promessas exageradas, redundância e linguagem que soe como rascunho de IA.

Manter consistência terminológica e tom de voz. Não usar material protegido além do permitido; citar ou parafrasear corretamente.

## Dirigir a identidade visual

Definir uma fonte da verdade estética antes de diagramar:

- conceito visual ligado à promessa e ao avatar;
- paleta principal e secundária com códigos de cor;
- pares tipográficos legíveis;
- regras para títulos, corpo, destaques, boxes, gráficos e ícones;
- estilo de imagem, capa e aberturas de capítulo;
- especificações de acessibilidade: contraste, tamanho legível, hierarquia e texto alternativo quando suportado.

Usar a capa como referência para todo o sistema visual. Para cada novo e-book, gerar obrigatoriamente a capa com a skill `imagegen` antes de diagramar o PDF. Esta preferência do usuário é autorização permanente para a produção visual dentro deste fluxo.

Especificar uma capa em proporção A4 vertical, clean, premium, minimalista e diretamente ligada ao tema. Integrar no prompt o título exato, subtítulo quando houver e o nome **Lucas Bueno**. Exigir texto legível, paleta coerente, alto contraste, sem logos de terceiros, sem marcas d’água e sem texto extra. Inspecionar a imagem gerada, salvar a escolhida como ativo do projeto e inseri-la como a primeira página do PDF. Não usar uma capa tipográfica genérica no PDF quando a imagem final existir.

## Produzir os arquivos

Manter primeiro uma fonte editável para revisão ativa. Usar a skill de documentos para DOCX, a de Google Docs quando o usuário pedir Drive, e a de PDF para exportação e verificação. Seguir integralmente as instruções dessas skills quando acionadas.

Ao diagramar:

1. aplicar estilos globais em vez de formatação manual repetida;
2. manter margens, grade, espaçamento e cabeçalhos consistentes;
3. controlar viúvas, órfãs, quebras ruins e páginas excessivamente densas;
4. numerar páginas e atualizar o sumário somente após estabilizar o layout;
5. inserir os ativos didáticos nos pontos planejados;
6. preservar links clicáveis e qualidade de imagem;
7. aplicar a imagem de capa gerada como capa real do PDF.

Entregar PDF para impressão quando a prioridade for alta fidelidade. Se também houver distribuição em tela, oferecer versão digital otimizada quando isso agregar valor.

## Verificar antes da entrega

Executar uma revisão editorial e visual final:

- promessa, avatar e conteúdo permanecem alinhados;
- transformação está completa e acionável;
- número de páginas e estrutura correspondem ao plano;
- sumário, numeração, links e referências estão corretos;
- ortografia, gramática, consistência e avisos legais foram revisados;
- autoria “Lucas Bueno” está correta onde aparecer;
- não há placeholders, campos editáveis visíveis, instruções ao autor, sugestões de CTA, comentários editoriais ou texto de bastidor;
- a capa é a imagem gerada, tem texto legível e corresponde ao tema;
- páginas foram renderizadas e inspecionadas visualmente;
- não há conteúdo cortado, sobreposição, baixa resolução ou contraste inadequado;
- arquivos abrem corretamente e nomes são claros.

Não declarar que o PDF, Canva ou flipbook foi concluído sem criar ou verificar o artefato correspondente.

## Preparar Canva e flipbook

Quando o usuário optar pelo Canva, fornecer ou executar o handoff com:

- fonte editável revisada;
- capa e ativos visuais;
- guia de estilo;
- mapa página a página;
- instrução para extrair as cores da capa e aplicar “Alterar tudo” por categoria;
- orientação para atualizar sumário e paginação no final;
- exportação em “PDF para impressão”.

Quando o usuário optar por flipbook, orientar a conversão no Reisine conforme o manual: criar conta para evitar expiração do link, escolher transição estilo “Livro”, testar em desktop e celular e integrar o link à área de membros. Tratar cadastro, upload e publicação como ações externas que podem exigir participação ou autorização do usuário.

## Entregar o pacote

Conforme o escopo, entregar:

- briefing estratégico;
- manuscrito ou fonte editável;
- PDF final verificado;
- capa e ativos visuais;
- guia de estilo e mapa de diagramação;
- copy da página de vendas;
- referências e avisos legais;
- checklist de QA;
- instruções ou link validado do flipbook.

Resumir premissas, decisões editoriais, arquivos gerados e qualquer etapa externa ainda pendente.
