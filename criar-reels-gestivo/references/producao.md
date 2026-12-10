# Produção local

Use o mesmo manifesto para a prévia e a renderização. Cada cena tem sua própria locução. Se um momento da história tiver dois quadros, use duas cenas com trechos de fala correspondentes. Use durações em segundos, com precisão de milissegundos. A soma dos tempos determina a duração.

Exemplo de `reel.json` na pasta de uma versão:

```json
{
  "title": "Do balcão ao financeiro",
  "logo": "logo-gestivo.png",
  "scenes": [
    {
      "image": "storyboard/01-caixa.png",
      "duration": 4,
      "headline": ["Vendi bem.", "Pra onde foi o dinheiro?"],
      "voice": "Vendi bem. Mas pra onde foi o dinheiro?"
    },
    {
      "image": "storyboard/02-pdv.png",
      "duration": 5,
      "headline": ["Registrei no PDV"],
      "cards": [{"text": "Venda · R$ 24", "at": 0.7}],
      "voice": "No Gestivo, registrei a venda do café e do croissant.",
      "zoom": [1.0, 1.08]
    },
    {
      "image": "storyboard/03-cta.png",
      "duration": 4,
      "headline": ["Da venda ao financeiro.", "Conheça o Gestivo."],
      "show_logo": true,
      "voice": "Da venda ao financeiro. Conheça o Gestivo."
    }
  ]
}
```

- Caminhos relativos são resolvidos a partir de `reel.json`. Copie o PNG oficial horizontal para fundo escuro para a pasta do Reel e use esse arquivo no storyboard e na edição. No repositório Gestivo, procure `Logo Horizontal/Dark BG.png` nos assets do frontend. Paleta: Graphite `#111827`, Petroleum `#0F3D4A`, Emerald `#10B981`, Lime `#A3E635`, Cloud `#F8FAFC` e Mint `#DDF7EC`.
- Use linhas curtas em `headline` e em cada `cards[].text`; cada item vira uma linha. `at` indica a entrada da cartela em segundos desde o começo da cena. `zoom` é opcional. Use `audio` no lugar de `voice` quando houver uma gravação WAV por cena.
- Se a pronúncia exigir ajuste, use `spoken` para a grafia fonética da fala aprovada (por exemplo, “pê dê vê”). Preserve `voice` como transcrição. Revise locuções que fiquem rápidas demais.

Antes da aprovação, execute apenas o storyboard. Esse comando requer Python e usa a biblioteca padrão:

```text
python "<skill>/scripts/reel.py" storyboard "<versão>/reel.json"
```

Entregue `storyboard.html` com os arquivos referenciados na mesma pasta. O storyboard mostra todos os textos; as entradas temporizadas das cartelas ocorrem no MP4.

Após aprovação, use Python com FFmpeg no PATH (ou `imageio-ffmpeg`) e, para síntese, `supertonic`. Instale dependências do PyPI em um ambiente temporário autorizado se necessário. O Supertonic baixa o modelo na primeira execução. A síntese é local e usa português e a voz F1. Opcionalmente, passe `--font` com o caminho de Inter Bold; o script tenta usar fontes disponíveis no sistema.

```text
python "<skill>/scripts/reel.py" render "<versão>/reel.json" --approved
```

O comando exporta `gestivo-reel.mp4` em H.264/AAC, 1080 × 1920 e 30 fps. O modelo de voz pode ser guardado fora da pasta de entregáveis com `--model-dir` para reaproveitar o download. Na entrega, indique a voz sintética e cite [Supertonic 3](https://huggingface.co/Supertone/supertonic-3) quando utilizado. Inspecione o vídeo exportado e quadros nas passagens com mais texto.
