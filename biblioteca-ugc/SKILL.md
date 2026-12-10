---
name: biblioteca-ugc
description: Cria e mantém uma biblioteca UGC privada em HTML para criadores. Use para configurar o perfil, organizar trabalhos por nicho e formato, ou adicionar, editar e remover vídeos pelo chat ou pelo painel.
---

# Biblioteca UGC

Crie uma página HTML para a própria criadora ou o próprio criador organizar o acervo de trabalhos UGC. É um painel interno: não inclua chamada para marcas, não publique nem compartilhe o conteúdo sem pedido explícito.

## Começo da conversa

Identifique se a pessoa quer criar a biblioteca, adicionar ou editar trabalhos, ajustar o perfil ou revisar o acervo. Leia os arquivos existentes antes de perguntar. Faça a entrevista em português, uma pergunta por vez, reaproveitando tudo que a pessoa já informou.

Na configuração, colete:

1. Nome de exibição e @usuário, se quiser.
2. Nichos e formatos de vídeo.
3. Identidade visual disponível: logo ou avatar, cores, fontes e referências. Tudo opcional.
4. Preferências do painel: filtros, ordem e informações internas.
5. Limites de confidencialidade para marcas, produtos, links, métricas e materiais de clientes.

Resuma as escolhas e mostre uma prévia para correção. Se faltar identidade visual, proponha uma opção provisória e identifique-a como sugestão. Não invente perfil, cliente, resultados ou trabalhos reais. Demos usam dados fictícios identificados como tal.

## Duas formas de manter o acervo

- **Pelo chat:** pergunte os dados que faltam, atualize o JSON fonte, preserve os demais trabalhos e gere de novo o HTML.
- **Pelo formulário no painel:** a pessoa adiciona, edita ou remove trabalhos no navegador. O navegador guarda as alterações localmente quando possível. Ela pode exportar o JSON atualizado ou baixar um HTML atualizado.

A página HTML é estática. Os dados do formulário não sincronizam sozinhos com outros dispositivos nem com a conversa. Para continuar pelo chat, a pessoa exporta o JSON no painel e o anexa ou cola na conversa. Quando a skill devolver um JSON atualizado, importe-o no painel. A importação combina trabalhos pelo ID e preserva os que já estavam no navegador. Não prometa sincronização automática ou armazenamento em nuvem.

## Dados de cada trabalho

Colete o que estiver disponível: título curto, link ou caminho autorizado, nicho, formato, resumo, tags, capa, data, marca e produto. Campos opcionais não devem virar barreira. Registre marcas, produtos, métricas e links somente se a pessoa permitir. Confira possíveis duplicatas usando ID, link e título. Mantenha IDs estáveis. Ao adicionar, preserve os trabalhos anteriores. Ao remover, explique a alteração e mantenha uma cópia recuperável.

Não baixe nem incorpore vídeos de plataformas sem acesso e autorização claros. Com apenas um link, use um botão para abrir a origem. Não use material privado de cliente sem autorização.

## Página e entrega

Use references/fluxo-e-dados.md para o processo e o esquema. Personalize assets/template.html com os dados aprovados. Inclua busca, filtros por nicho e formato, contagem, estado vazio e controles para cadastrar, editar e remover. Garanta navegação por teclado, foco visível, leitura em telas estreitas e estados que não dependem só de cor.

Entregue o HTML atualizado e o JSON fonte. Explique que o formulário guarda dados no navegador e que exportar/importar JSON faz a ponte com o chat. Não publique, hospede ou compartilhe a biblioteca sem solicitação explícita.

