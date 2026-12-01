"""
Translates the final contest infographic (TRABAJO DALMIRO PNG.pdf) to English.

Only the text layer changes: each Spanish line is removed (background, chart
lines and shapes are untouched) and the English line is written at the same
baseline, with the same Barlow weight, size, colour and alignment.

Usage (from the project root):
    .venv\\Scripts\\python.exe traducir_pdf_en.py
"""
import os
import pymupdf

SRC = "TRABAJO DALMIRO PNG.pdf"
DST = "TRABAJO DALMIRO PNG - EN.pdf"
FONTS_DIR = "fonts"

# Spanish line -> (English text, alignment). Alignment: "center" keeps the
# original centre point, "left" keeps the original start x.
# Lines split into several coloured spans are handled in GROUPS below.
TRANSLATIONS = {
    "SOFTWARE: MENOS BRECHA SALARIAL,": ("SOFTWARE: SMALLER PAY GAP,", "center"),
    "MISMA PARTICIPACIÓN FEMENINA.": ("SAME FEMALE PARTICIPATION.", "center"),
    "¿Por qué la brecha salarial cayó a la mitad pero la inclusión laboral lleva 26 años estancada?":
        ("Why did the pay gap fall by half while women's labor inclusion has been stalled for 26 years?", "center"),
    "Diferencia Salarial (%)": ("Pay Gap (%)", "center"),
    "19,9%": ("19.9%", "left"),
    "39,9%": ("39.9%", "left"),
    "en la brecha de ingresos": ("in the earnings gap", "center"),
    "Evolución de la Participación Femenina: Sector SSI vs. Total Economía (1996-2022)":
        ("Evolution of Female Participation: SSI Sector vs. Total Economy (1996-2022)", "left"),
    "Pérdida de la ventaja relativa y convergencia por estancamiento tecnológico":
        ("Loss of relative advantage and convergence through stagnation in tech", "left"),
    "Participación femenina en Software (SSI)": ("Female participation in Software (SSI)", "left"),
    "Promedio de la Economía Nacional": ("National Economy Average", "left"),
    "Año de registro": ("Year", "center"),
    "Estancamiento Relativo:": ("Relative Stagnation:", "center"),
    "Mientras la economía general incrementó la presencia femenina en 6.4 puntos porcentuales,":
        ("While the overall economy increased female presence by 6.4 percentage points,", "center"),
    "el sector Software permaneció inmóvil en el 33%, perdiendo su liderazgo histórico.":
        ("the Software sector stayed flat at 33%, losing its historical lead.", "center"),
    "32,9%": ("32.9%", "left"),
    "26,8%": ("26.8%", "left"),
    "33,0%": ("33.0%", "left"),
    "33,2%": ("33.2%", "left"),
    "Participación femenina sobre el total del empleo (%)":
        ("Female share of total employment (%)", "center"),
    '"Una historia en dos tiempos: cómo el sector Software corrigió la brecha de ingresos por género dentro':
        ("“A story in two acts: how the Software sector closed the gender pay gap inside", "center"),
    "de sus oﬁcinas, pero perdió la ventaja competitiva para sumar más talento femenino":
        ("its offices, but lost the competitive edge to bring more female talent", "center"),
    "a la revolución digital”": ("into the digital revolution”", "center"),
    "Fuente: ArgenData (Fundación Fundar), Repositorio de datos abiertos (github.com/argendatafundar/data/tree/main/SEBACO) — Procesamiento sobre archivos CSV 15 y 16.)":
        ("Source: ArgenData (Fundación Fundar), Open data repository (github.com/argendatafundar/data/tree/main/SEBACO) — Processing of CSV files 15 and 16.", "center"),
}

# Multi-colour lines: the Spanish spans (in order) -> English pieces, each
# keeping the colour of the span it replaces. The group is re-centred.
GROUPS = [
    (["Reducción de", "20 puntos porcentuales"], ["Reduction of ", "20 percentage points"]),
]

MAX_WIDTH = 530  # keep every line inside the page/quote box (pt)


def norm(t):
    return t.strip()


def rgb(c):
    return ((c >> 16) & 255) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255


def font_for(span_font):
    base = span_font.split("+")[-1]
    return base, os.path.join(FONTS_DIR, base + ".ttf")


def main():
    doc = pymupdf.open(SRC)
    page = doc[0]

    spans = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            for s in line["spans"]:
                s["dir"] = line["dir"]
                spans.append(s)

    by_text = {norm(s["text"]): s for s in spans}
    jobs = []  # (list of (text, span), alignment)

    for es, (en, align) in TRANSLATIONS.items():
        s = by_text.get(norm(es))
        if s is None:
            raise SystemExit(f"Spanish line not found in PDF: {es!r}")
        jobs.append(([(en, s)], align))

    for es_parts, en_parts in GROUPS:
        parts = []
        for es, en in zip(es_parts, en_parts):
            s = by_text.get(norm(es))
            if s is None:
                raise SystemExit(f"Spanish span not found in PDF: {es!r}")
            parts.append((en, s))
        jobs.append((parts, "center"))

    # 1) Remove only the Spanish text (no fill, keep images and vector art).
    #    Rects are shrunk a little so neighbouring lines are not touched.
    for parts, _ in jobs:
        for _, s in parts:
            r = pymupdf.Rect(s["bbox"])
            if s["dir"] == (1.0, 0.0):
                r = pymupdf.Rect(r.x0, r.y0 + 3, r.x1, r.y1 - 3)
            else:
                r = pymupdf.Rect(r.x0 + 2, r.y0, r.x1 - 2, r.y1)
            page.add_redact_annot(r, fill=False)
    page.apply_redactions(
        images=pymupdf.PDF_REDACT_IMAGE_NONE,
        graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
        text=pymupdf.PDF_REDACT_TEXT_REMOVE,
    )

    # 2) Write the English text.
    fonts = {}
    for parts, align in jobs:
        measured = []
        for en, s in parts:
            name, path = font_for(s["font"])
            if name not in fonts:
                page.insert_font(fontname=name, fontfile=path)
                fonts[name] = pymupdf.Font(fontfile=path)
            measured.append((en, s, name, fonts[name]))

        size = measured[0][1]["size"]
        total = sum(f.text_length(en, size) for en, _, _, f in measured)
        if total > MAX_WIDTH:
            size *= MAX_WIDTH / total
            total = MAX_WIDTH

        first, last = measured[0][1], measured[-1][1]
        ox, oy = first["origin"]

        if first["dir"] == (1.0, 0.0):  # horizontal text
            if align == "center":
                cx = (first["bbox"][0] + last["bbox"][2]) / 2
                x = cx - total / 2
            else:
                x = ox
            for en, s, name, f in measured:
                page.insert_text((x, oy), en, fontname=name, fontsize=size, color=rgb(s["color"]))
                x += f.text_length(en, size)
        else:  # vertical axis label, reads bottom-to-top
            en, s, name, f = measured[0]
            y0, y1 = s["bbox"][1], s["bbox"][3]
            y = (y0 + y1) / 2 + total / 2
            page.insert_text((ox, y), en, fontname=name, fontsize=size,
                             color=rgb(s["color"]), rotate=90)

    doc.set_metadata({**doc.metadata, "title": "TRABAJO DALMIRO PNG - EN"})
    doc.save(DST, garbage=4, deflate=True)
    print(f"Saved: {DST}")


if __name__ == "__main__":
    main()
