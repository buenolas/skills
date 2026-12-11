---
name: bubas-proposta-comercial
description: Crie propostas comerciais em PDF de uma página para a Bubas Software, seguindo o modelo visual da proposta da Renata. Ao acionar a skill, pergunte primeiro as condições comerciais; depois gere o PDF com a logo e o mesmo layout.
---

# Proposta comercial Bubas Software

Crie um PDF comercial de uma página, no mesmo modelo visual definido pelo gerador desta skill. Mantenha logo, paleta, composição, tipografia, hierarquia, cartões de preço, área de condição especial, validade e fechamento. Altere o conteúdo comercial informado para cada proposta.

## Coleta obrigatória

Sempre que esta skill for acionada, pergunte primeiro quais condições comerciais devem aparecer, mesmo que a solicitação de ativação já contenha alguns valores. Faça uma única pergunta organizada, com estes campos:

- Nome da pessoa ou empresa destinatária.
- Implementação: preço de referência e preço proposto.
- Suporte mensal: preço de referência e preço proposto.
- Forma ou etapas de pagamento da implementação.
- Validade da proposta (sugira 7 dias se a pessoa não tiver preferência).
- Observação ou condição especial para explicar o que o valor do suporte cobre, se houver.

A pessoa pode responder em texto livre. Não preencha campos ausentes por conta própria, exceto sugerir validade de 7 dias; pergunte novamente se destinatário ou preços ficarem ambíguos. Não reutilize valores da proposta anterior. Não invente escopo do projeto, serviços, garantias ou condições.

Após receber as condições, confirme apenas o que estiver ambíguo. Escreva o texto da observação especial com clareza e tom comercial, sem expor justificativas privadas dadas como contexto. Preserve o sentido dos termos informados.

## Geração

1. Use o gerador em `scripts/create_proposal.py`, o logo em `assets/logo-bubas-rounded.png` e as dependências descritas em `requirements.txt`.
2. Crie um JSON temporário com os campos abaixo e rode `python scripts/create_proposal.py --config <arquivo.json>`:

   - `client`: destinatário.
   - `implementation_original` e `implementation_offer`: valores de referência e proposto.
   - `support_original_monthly` e `support_offer_monthly`: valores de referência e proposto por mês.
   - `payment_terms`: etapas de pagamento da implementação.
   - `validity_days`: validade em dias.
   - `special_title`: título curto da condição especial; use `Condição especial para {client}` quando houver observação.
   - `special_text`: condição especial fornecida ou aprovada pela pessoa.
   - `output`: caminho opcional para o PDF final.

3. Salve o PDF final em um local acessível à pessoa e forneça um link para ele.
4. Preserve a página única e o modelo gráfico. Ajuste apenas textos ou quebras de linha para caber; não remova a logo ou componentes do modelo. Não inclua na proposta notas internas, explicações sobre o processo ou texto do prompt.

Se ReportLab ou Pillow não estiverem disponíveis no ambiente, instale as dependências listadas em `requirements.txt` e execute o gerador. Não altere o modelo para contornar uma falha de dependência.
