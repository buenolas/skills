#!/usr/bin/env python3
"""Generate the one-page Bubas Software proposal from a JSON conditions file."""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
LOGO = ROOT / "assets" / "logo-bubas-rounded.png"


def fit_text(c, text, x, y, max_width, face, size, color, min_size=6.5):
    current = size
    while current > min_size and stringWidth(text, face, current) > max_width:
        current -= 0.25
    c.setFillColor(color)
    c.setFont(face, current)
    c.drawString(x, y, text)


def money(value: str) -> str:
    value = str(value).strip()
    if not value:
        raise ValueError("Preço não pode ficar em branco.")
    return value if value.lower().startswith("r$") else f"R$ {value}"


def wrap(text: str, face: str, size: float, max_width: float) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if current and stringWidth(candidate, face, size) > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines


def slug(text: str) -> str:
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]+", "_", normalized).strip("_") or "Cliente"


def required(config: dict, key: str) -> str:
    value = str(config.get(key, "")).strip()
    if not value:
        raise ValueError(f"Campo obrigatório ausente: {key}")
    return value


def create(config: dict, output: Path) -> None:
    client = required(config, "client")
    implementation_original = money(required(config, "implementation_original"))
    implementation_offer = money(required(config, "implementation_offer"))
    support_original = money(required(config, "support_original_monthly"))
    support_offer = money(required(config, "support_offer_monthly"))
    payment_terms = required(config, "payment_terms")
    validity = int(config.get("validity_days", 7))
    special_text = str(config.get("special_text", "")).strip()
    special_title = str(config.get("special_title", "")).strip()
    if special_text and not special_title:
        special_title = f"Condição especial para {client}"

    W, H = A4
    c = canvas.Canvas(str(output), pagesize=A4)
    c.setTitle(f"Proposta Comercial | Bubas Software para {client}")
    c.setAuthor("Bubas Software")

    navy = HexColor("#111722")
    orange = HexColor("#FF5738")
    cream = HexColor("#F7F4ED")
    ink = HexColor("#202633")
    muted = HexColor("#737987")
    pale = HexColor("#FFF0E9")
    line = HexColor("#E8E5DE")

    # Background and dark brand header.
    c.setFillColor(cream)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(navy)
    c.rect(0, H - 245, W, 245, fill=1, stroke=0)
    c.setFillColor(HexColor("#1C2635"))
    c.circle(W - 5, H - 22, 95, fill=1, stroke=0)
    c.setFillColor(orange)
    c.circle(W - 5, H - 22, 52, fill=1, stroke=0)

    # The complete supplied logo badge, including the rounded beige background.
    c.drawImage(ImageReader(str(LOGO)), 42, H - 91, 58, 58, mask="auto")
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(112, H - 55, "BUBAS")
    c.setFillColor(HexColor("#C7CCD4"))
    c.setFont("Helvetica", 8.5)
    c.drawString(112, H - 70, "SOFTWARE")

    c.setFillColor(orange)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(44, H - 132, "PROPOSTA COMERCIAL")
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 29)
    c.drawString(44, H - 173, "Uma parceria leve,")
    c.drawString(44, H - 208, "com espaço para crescer.")
    c.setFillColor(HexColor("#D2D6DC"))
    c.setFont("Helvetica", 10.5)
    fit_text(c, f"Condições especiais preparadas para {client}", 45, H - 229, W - 90, "Helvetica", 10.5, HexColor("#D2D6DC"))

    c.setFillColor(ink)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(44, H - 286, "Investimento")
    c.setFillColor(muted)
    c.setFont("Helvetica", 9.5)
    c.drawString(44, H - 304, "Valores especiais para viabilizar o início do projeto.")
    c.setFillColor(orange)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawRightString(W - 44, H - 286, f"VÁLIDA POR {validity} DIAS")

    x1, gap = 44, 14
    cw = (W - 88 - gap) / 2
    y, ch = H - 475, 144
    for x in (x1, x1 + cw + gap):
        c.setFillColor(white)
        c.roundRect(x, y, cw, ch, 12, fill=1, stroke=0)

    c.setFillColor(orange)
    c.roundRect(x1 + 16, y + ch - 34, 89, 19, 9, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 7)
    c.drawCentredString(x1 + 60.5, y + ch - 27, "PAGAMENTO ÚNICO")
    c.setFillColor(ink)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x1 + 16, y + ch - 57, "Implementação")
    c.setFillColor(muted)
    c.setFont("Helvetica", 9)
    original_width = stringWidth(implementation_original, "Helvetica", 9)
    c.drawString(x1 + 16, y + ch - 78, implementation_original)
    c.setStrokeColor(line)
    c.setLineWidth(1)
    c.line(x1 + 16, y + ch - 75, x1 + 16 + original_width, y + ch - 75)
    c.setFillColor(orange)
    fit_text(c, implementation_offer, x1 + 16, y + 31, cw - 32, "Helvetica-Bold", 26, orange, 16)

    x2 = x1 + cw + gap
    c.setFillColor(navy)
    c.roundRect(x2 + 16, y + ch - 34, 90, 19, 9, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 7)
    c.drawCentredString(x2 + 61, y + ch - 27, "RECORRENTE")
    c.setFillColor(ink)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x2 + 16, y + ch - 57, "Suporte mensal")
    c.setFillColor(muted)
    c.setFont("Helvetica", 9)
    support_original_label = f"{support_original} / mês"
    original_width = stringWidth(support_original_label, "Helvetica", 9)
    c.drawString(x2 + 16, y + ch - 78, support_original_label)
    c.setStrokeColor(line)
    c.line(x2 + 16, y + ch - 75, x2 + 16 + original_width, y + ch - 75)
    c.setFillColor(navy)
    fit_text(c, support_offer, x2 + 16, y + 31, cw - 65, "Helvetica-Bold", 26, navy, 16)
    c.setFillColor(muted)
    c.setFont("Helvetica", 8.5)
    c.drawString(x2 + cw - 54, y + 41, "/ mês")

    c.setFillColor(ink)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(x1 + 4, y - 25, "Pagamento da implementação")
    fit_text(c, payment_terms, x1 + 4, y - 43, cw - 8, "Helvetica", 8, muted, 6.5)

    if special_text:
        bx, by, bw, bh = 44, H - 591, W - 88, 62
        c.setFillColor(pale)
        c.roundRect(bx, by, bw, bh, 10, fill=1, stroke=0)
        c.setFillColor(orange)
        c.roundRect(bx + 13, by + 15, 4, 32, 2, fill=1, stroke=0)
        fit_text(c, special_title, bx + 28, by + 43, bw - 50, "Helvetica-Bold", 9.5, ink, 7)
        body_size = 8.6
        body_lines = wrap(special_text, "Helvetica", body_size, bw - 56)
        while len(body_lines) > 2 and body_size > 6.5:
            body_size -= 0.25
            body_lines = wrap(special_text, "Helvetica", body_size, bw - 56)
        if len(body_lines) > 2:
            raise ValueError("A observação especial não cabe no modelo. Resuma o texto antes de gerar o PDF.")
        c.setFillColor(muted)
        c.setFont("Helvetica", body_size)
        for i, text in enumerate(body_lines):
            c.drawString(bx + 28, by + 25 - 13 * i, text)

    panel_y, panel_h = 65, 94
    c.setFillColor(navy)
    c.roundRect(44, panel_y, W - 88, panel_h, 13, fill=1, stroke=0)
    c.setFillColor(orange)
    c.roundRect(62, panel_y + panel_h - 34, 4, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(78, panel_y + panel_h - 27, "Pronta para dar o próximo passo?")
    c.setFillColor(HexColor("#D2D6DC"))
    c.setFont("Helvetica", 9)
    c.drawString(78, panel_y + panel_h - 48, "A Bubas Software está ao seu lado para colocar o projeto em movimento.")
    c.setFillColor(orange)
    c.circle(W - 76, panel_y + 28, 4, fill=1, stroke=0)

    # Portuguese month name independent of the computer's locale.
    months = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
    now = datetime.now(timezone(timedelta(hours=-3)))
    date_text = f"{now.day} de {months[now.month - 1]} de {now.year}"
    c.setFillColor(muted)
    c.setFont("Helvetica", 7.5)
    c.drawRightString(W - 44, 35, date_text)

    c.showPage()
    c.save()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path, help="JSON file with proposal terms")
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    output = Path(config.get("output") or f"Proposta_Comercial_Bubas_{slug(config.get('client', 'Cliente'))}.pdf")
    if not output.is_absolute():
        output = Path.cwd() / output
    output.parent.mkdir(parents=True, exist_ok=True)
    create(config, output)
    print(output.resolve())


if __name__ == "__main__":
    main()




