# Usage: uv run --with python-docx,reportlab,pillow python scripts/make_samples.py
# Writes every file in files/. All names, companies and figures are made up.
import io
import math
from pathlib import Path

from docx import Document
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

OUT = Path(__file__).resolve().parent.parent / "files"
OUT.mkdir(exist_ok=True)
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

ORDERS = [
    ("1001", "2026-03-02", "Oak desk", 2, 180.00),
    ("1002", "2026-03-05", "Desk lamp", 5, 24.50),
    ("1003", "2026-03-09", "Office chair", 3, 95.00),
    ("1004", "2026-03-12", "Bookcase", 1, 140.00),
    ("1005", "2026-03-20", "Monitor stand", 4, 32.75),
]


def report():
    doc = Document()
    doc.add_heading("Maple Street Studio: March report", 0)
    doc.add_paragraph("Five orders came in during March. Desks and chairs made up most of the month.")
    doc.add_heading("Orders", 1)
    table = doc.add_table(rows=1, cols=5, style="Light Grid Accent 1")
    for cell, text in zip(table.rows[0].cells, ("Order", "Date", "Item", "Quantity", "Unit price")):
        cell.text = text
    for row in ORDERS:
        cells = table.add_row().cells
        for cell, value in zip(cells, row):
            cell.text = f"{value:.2f}" if isinstance(value, float) else str(value)
    doc.add_heading("Next month", 1)
    for line in ("Restock the desk lamps", "Photograph the new bookcase", "Send the April price list"):
        doc.add_paragraph(line, style="List Bullet")
    doc.save(OUT / "report.docx")


def orders():
    lines = ["order,date,item,quantity,unit_price"] + [f"{o},{d},{i},{q},{p:.2f}" for o, d, i, q, p in ORDERS]
    (OUT / "orders.csv").write_text("\n".join(lines) + "\n")


def invoice(name, number, month, lines):
    pdf = canvas.Canvas(str(OUT / name), pagesize=A4, invariant=1)
    _, height = A4
    pdf.setTitle(f"Invoice {number}")
    pdf.setFont("Helvetica-Bold", 24)
    pdf.drawString(60, height - 80, f"Invoice {number}")
    pdf.setFont("Helvetica", 12)
    pdf.drawString(60, height - 105, f"Maple Street Studio, {month} 2026")
    y = height - 160
    for item, price in lines:
        pdf.drawString(60, y, item)
        pdf.drawRightString(500, y, f"{price:.2f}")
        y -= 24
    pdf.line(60, y + 8, 500, y + 8)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(60, y - 14, "Total")
    pdf.drawRightString(500, y - 14, f"{sum(p for _, p in lines):.2f}")
    pdf.save()


def handbook():
    pdf = canvas.Canvas(str(OUT / "handbook.pdf"), pagesize=A4, invariant=1)
    pdf.setTitle("Studio handbook")
    for number, title in enumerate(("Welcome", "Opening hours", "Deliveries", "Returns", "Safety", "Contacts"), 1):
        pdf.setFont("Helvetica-Bold", 28)
        pdf.drawString(60, 740, title)
        pdf.setFont("Helvetica", 13)
        pdf.drawString(60, 705, f"Studio handbook, page {number} of 6.")
        pdf.showPage()
    pdf.save()


def scan():
    page = Image.new("L", (1240, 1754), 250)
    draw = ImageDraw.Draw(page)
    big, small = ImageFont.truetype(FONT, 60), ImageFont.truetype(FONT, 36)
    draw.text((130, 160), "Delivery note 5521", font=big, fill=30)
    for i, line in enumerate(("Received on 14 March 2026", "Two oak desks, one bookcase", "All boxes were closed and dry", "Signed at the front desk")):
        draw.text((130, 310 + i * 70), line, font=small, fill=40)
    page = page.filter(ImageFilter.GaussianBlur(0.6))
    data = io.BytesIO()
    page.save(data, "JPEG", quality=80)
    data.seek(0)
    pdf = canvas.Canvas(str(OUT / "scan.pdf"), pagesize=A4, invariant=1)
    pdf.drawImage(ImageReader(data), 0, 0, *A4)
    pdf.save()


def mug(size=1200):
    s = 2
    w = size * s
    img = Image.new("RGB", (w, w))
    draw = ImageDraw.Draw(img)
    for y in range(w):
        t = y / w
        draw.line((0, y, w, y), fill=(int(214 - 30 * t), int(226 - 26 * t), int(232 - 40 * t)))
    draw.rectangle((0, int(w * 0.72), w, w), fill=(181, 142, 104))
    shadow = Image.new("L", (w, w), 0)
    ImageDraw.Draw(shadow).ellipse((int(w * .25), int(w * .74), int(w * .78), int(w * .86)), fill=120)
    img.paste((90, 66, 46), mask=shadow.filter(ImageFilter.GaussianBlur(w * 0.02)))
    draw = ImageDraw.Draw(img)
    draw.ellipse((int(w * .60), int(w * .40), int(w * .80), int(w * .68)), outline=(176, 44, 40), width=int(w * .04))
    left, right, top, bottom = int(w * .28), int(w * .68), int(w * .32), int(w * .78)
    for x in range(left, right):
        t = (x - left) / (right - left)
        light = 0.62 + 0.45 * math.sin(math.pi * min(1, t * 1.15 + 0.1))
        lift = int(math.sqrt(max(0, 1 - (2 * t - 1) ** 2)) * w * .05)
        draw.line((x, top, x, bottom + lift), fill=tuple(min(255, int(c * light)) for c in (214, 58, 50)))
    draw.ellipse((left, top - int(w * .05), right, top + int(w * .05)), fill=(232, 96, 86))
    draw.ellipse((left + int(w * .02), top - int(w * .036), right - int(w * .02), top + int(w * .04)), fill=(74, 42, 28))
    return img.resize((size, size), Image.LANCZOS)


report()
orders()
invoice("invoice-march.pdf", "2026-03", "March", [("Two oak desks", 360.00), ("Five desk lamps", 122.50)])
invoice("invoice-april.pdf", "2026-04", "April", [("Three office chairs", 285.00), ("One bookcase", 140.00)])
handbook()
scan()
picture = mug()
picture.save(OUT / "mug.jpg", quality=95)
picture.save(OUT / "mug.png")
(OUT / "not-a-pdf.pdf").write_text("This is plain text with a .pdf name. Novitora refuses it.\n")
