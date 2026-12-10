# Assets com image gen

Use o ImageGen nativo do Codex para gerar os assets; não pare no prompt nem peça ao usuário para executar a geração. Siga também a skill `$imagegen` para compor o prompt, preservar transparência e localizar/salvar a saída em arquivo. O padrão visual é 3D editorial fosco quando combinar com a peça. O usuário aprova a imagem âncora antes de ela ser usada ou de criar variações.

**Image gen é só para assets**: um objeto ou uma composição com ambiente. Nunca a peça pronta (texto, layout e marca são feitos em HTML) e nunca pessoa real (personagem estilizado sem rosto pode).

## 1. Antes de gerar, descartar nesta ordem
1. Print ou markup real do produto.
2. Asset já existente em `carrosseis/assets/*/manifest.json`.
3. Composição em HTML/CSS (cards, chips, formas).

## 2. Tipos
| Tipo | Uso | Fundo |
|---|---|---|
| Objeto | metáfora num slide | transparente |
| Personagem | pessoa em situação, sem rosto | transparente |
| Cena | capa com contexto, área livre para título | cheio, 4:5 |
| Cenário | personagem dentro do ambiente, a série inteira | cheio, 4:5 |
| Ícone | chips e listas, legível em 64px | transparente |

O estilo padrão recomendado é **3D editorial fosco**: consistente, sem cara de banco de imagem e fácil de manter em série. Objeto realista (fotográfico) só em caso bem específico, quando o tema pede aquele objeto real.

### Cenário (cena com personagem)
Quando o roteiro é uma situação vivida, o asset é a **cena inteira**: personagem sem rosto dentro do ambiente, gerado de uma vez (nunca personagem e cenário separados para montar depois). Conceito ou metáfora continua com objeto.
- Texto no terço superior; cena embaixo, de borda a borda, sem card.
- Uma cena por série: mesmo personagem, set e luz. Muda enquadramento, pose e objetos, e o ambiente acompanha o texto.
- A primeira cena aprovada é a âncora das seguintes.
- Pessoa real nunca; personagem estilizado pode.

## 3. Anatomia do prompt
Uma linha por bloco, nesta ordem:
1. **Sujeito** concreto.
2. **Função:** onde entra e o que comunica.
3. **Âncora:** anexe a imagem aprovada da série ("siga exatamente o estilo da imagem anexada").
4. **Material e luz:** 3D fosco, plástico macio, cantos arredondados, luz de estúdio suave do alto à esquerda, sombra de contato leve.
5. **Paleta** em hex, de `marca.json`. No máximo um acento extra.
6. **Composição:** centralizado, ângulo 3/4, ~70% do quadro, margem livre.
7. **Fundo e tamanho:** transparente, PNG, 2048×2048 ou mais.
8. **Restrições:** sem texto, letras, logos, rosto, glossy, cromado, neon, sparkles.

## 4. Fluxo
1. Monte o prompt e gere uma única imagem âncora com o ImageGen nativo. Para objeto, personagem ou ícone, peça fundo transparente; para cena/cenário, use fundo cheio. Não solicite que o usuário gere o arquivo.
2. Mostre a âncora e aguarde aprovação. Se recusada, pergunte o que incomodou, altere **um** bloco do prompt, gere outra âncora e registre o ajuste no `GOSTO.md`.
3. Aprovada: copie o PNG escolhido da saída do ImageGen (normalmente em `CODEX_HOME/generated_images/`) para a pasta do projeto; essa imagem vira a âncora da série. Para cada variação, faça uma chamada separada ao ImageGen e anexe a âncora local em `referenced_image_paths`, trocando só o sujeito.
4. Gere até 10 assets por série, em chamadas separadas, sempre com a âncora anexada. Não dependa de geração manual pelo usuário nem de um parâmetro de lote que a ferramenta nativa não ofereça.
5. Checagem: fundo transparente de verdade, sem texto ou objeto estranho, mesma luz e ângulo, legível pequeno, 2048px ou mais.
6. Copie cada resultado escolhido para `carrosseis/assets/3d/<serie>/NN-nome.png`, preserve o canal alpha quando transparente e registre no `manifest.json` com o campo `use`. Nunca deixe um asset usado pelo projeto apenas em `CODEX_HOME/generated_images/`.

## 5. Modelo
```
Crie um objeto 3D: [SUJEITO].
Uso: asset de carrossel da [MARCA] para comunicar [IDEIA].
Siga exatamente o estilo da imagem de referência anexada.
Estilo: 3D editorial fosco, plástico macio, cantos arredondados, luz de estúdio suave do alto à esquerda, sombra de contato leve.
Paleta: [PRIMÁRIA], [APOIO 1], [APOIO 2] e branco.
Composição: centralizado, ângulo 3/4, ocupando ~70% do quadro.
Fundo transparente, PNG, 2048x2048.
Não incluir: texto, letras, logos, rostos, brilho glossy, cromado, neon, sparkles.
```
Personagem: acrescente "pessoa sem traços faciais, proporções levemente estilizadas, roupa nas cores da marca, pose que mostra [AÇÃO]".
Cena: troque o fundo por "fundo cheio claro, proporção 4:5, área livre no terço superior para o título".
Cenário: "Crie uma cena 3D: [PERSONAGEM] [AÇÃO] em [AMBIENTE], com [OBJETOS QUE CONTAM A HISTÓRIA]. Personagem sem traços faciais, roupa nas cores da marca. Siga o personagem, o ambiente e a luz da imagem anexada. 4:5, terço superior livre, cena encostando nas bordas laterais e inferior."

No Codex, peça também: "salve em carrosseis/assets/3d/<serie>/NN-nome.png e me mostre".
