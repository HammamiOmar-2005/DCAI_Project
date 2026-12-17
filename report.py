from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon, Circle
from reportlab.graphics import renderPDF
from reportlab.platypus.flowables import Flowable
import math

W, H = A4
BLUE = colors.HexColor("#1A56DB")
LIGHT_BLUE = colors.HexColor("#EBF5FF")
DARK = colors.HexColor("#111827")
GRAY = colors.HexColor("#6B7280")
LIGHT_GRAY = colors.HexColor("#F3F4F6")
BORDER_GRAY = colors.HexColor("#E5E7EB")
ORANGE = colors.HexColor("#F59E0B")
GREEN = colors.HexColor("#10B981")
RED = colors.HexColor("#EF4444")
WHITE = colors.white

def make_styles():
    s = getSampleStyleSheet()
    base = dict(fontName="Helvetica", textColor=DARK)
    styles = {
        "cover_title": ParagraphStyle("cover_title", fontSize=26, leading=32,
            fontName="Helvetica-Bold", textColor=WHITE, alignment=TA_CENTER),
        "cover_sub": ParagraphStyle("cover_sub", fontSize=13, leading=18,
            fontName="Helvetica", textColor=colors.HexColor("#BFDBFE"), alignment=TA_CENTER),
        "cover_meta": ParagraphStyle("cover_meta", fontSize=10, leading=14,
            fontName="Helvetica", textColor=colors.HexColor("#DBEAFE"), alignment=TA_CENTER),
        "section_title": ParagraphStyle("section_title", fontSize=14, leading=18,
            fontName="Helvetica-Bold", textColor=WHITE, alignment=TA_LEFT,
            leftIndent=0, spaceBefore=6),
        "body": ParagraphStyle("body", fontSize=10, leading=15,
            fontName="Helvetica", textColor=DARK, alignment=TA_JUSTIFY, spaceAfter=4),
        "body_bold": ParagraphStyle("body_bold", fontSize=10, leading=15,
            fontName="Helvetica-Bold", textColor=DARK, spaceAfter=2),
        "bullet": ParagraphStyle("bullet", fontSize=10, leading=15,
            fontName="Helvetica", textColor=DARK, leftIndent=14,
            bulletIndent=4, spaceAfter=2),
        "label": ParagraphStyle("label", fontSize=9, leading=12,
            fontName="Helvetica-Bold", textColor=GRAY),
        "caption": ParagraphStyle("caption", fontSize=9, leading=12,
            fontName="Helvetica-Oblique", textColor=GRAY, alignment=TA_CENTER),
        "small": ParagraphStyle("small", fontSize=8.5, leading=12,
            fontName="Helvetica", textColor=GRAY),
        "highlight": ParagraphStyle("highlight", fontSize=10, leading=15,
            fontName="Helvetica", textColor=colors.HexColor("#1E40AF"),
            backColor=LIGHT_BLUE, leftIndent=10, rightIndent=10,
            spaceBefore=4, spaceAfter=4),
        "table_header": ParagraphStyle("table_header", fontSize=9, leading=12,
            fontName="Helvetica-Bold", textColor=WHITE, alignment=TA_CENTER),
        "table_cell": ParagraphStyle("table_cell", fontSize=9, leading=13,
            fontName="Helvetica", textColor=DARK, alignment=TA_LEFT),
        "footer": ParagraphStyle("footer", fontSize=8, leading=10,
            fontName="Helvetica", textColor=GRAY, alignment=TA_CENTER),
    }
    return styles

ST = make_styles()

# ─── Cover Page ────────────────────────────────────────────────────────────────
class CoverPage(Flowable):
    def __init__(self):
        Flowable.__init__(self)
        self.width = W - 4*cm
        self.height = H - 4*cm

    def draw(self):
        c = self.canv
        pw, ph = self.width, self.height

        # Background
        c.setFillColor(BLUE)
        c.rect(0, 0, pw, ph, fill=1, stroke=0)

        # Decorative circles
        c.setFillColor(colors.HexColor("#1E40AF"))
        c.circle(pw - 60, ph - 60, 90, fill=1, stroke=0)
        c.setFillColor(colors.HexColor("#1D4ED8"))
        c.circle(60, 60, 60, fill=1, stroke=0)
        c.setFillColor(colors.HexColor("#2563EB"))
        c.circle(pw/2, -30, 50, fill=1, stroke=0)

        # White line accent
        c.setStrokeColor(colors.HexColor("#60A5FA"))
        c.setLineWidth(1.5)
        c.line(40, ph - 130, pw - 40, ph - 130)

        # Course tag
        c.setFillColor(colors.HexColor("#1E40AF"))
        c.roundRect(pw/2 - 130, ph - 100, 260, 26, 6, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont("Helvetica", 9)
        c.drawCentredString(pw/2, ph - 88, "Soft Skills for Digital & AI Engineers")

        # Main title
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 22)
        c.drawCentredString(pw/2, ph - 160, "Structured Problem Solving")
        c.setFont("Helvetica-Bold", 20)
        c.drawCentredString(pw/2, ph - 185, "in Digital & AI Contexts")

        # Divider
        c.setStrokeColor(colors.HexColor("#60A5FA"))
        c.setLineWidth(1)
        c.line(pw/2 - 80, ph - 200, pw/2 + 80, ph - 200)

        # Problem statement
        c.setFillColor(colors.HexColor("#BFDBFE"))
        c.setFont("Helvetica", 12)
        c.drawCentredString(pw/2, ph - 225, "Problem: AI Tools Are Inaccessible")
        c.drawCentredString(pw/2, ph - 242, "to Non-English Speakers")

        # Browser icon (simple)
        bx, by, bw, bh = pw/2 - 45, ph - 340, 90, 65
        c.setFillColor(colors.HexColor("#1E40AF"))
        c.roundRect(bx, by, bw, bh, 8, fill=1, stroke=0)
        c.setFillColor(colors.HexColor("#60A5FA"))
        c.rect(bx + 2, by + bh - 16, bw - 4, 14, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.circle(bx + 12, by + bh - 9, 3, fill=1, stroke=0)
        c.circle(bx + 22, by + bh - 9, 3, fill=1, stroke=0)
        c.roundRect(bx + 30, by + bh - 13, bw - 36, 8, 3, fill=1, stroke=0)
        # globe lines
        c.setFillColor(colors.HexColor("#DBEAFE"))
        c.roundRect(bx + 8, by + 8, bw - 16, bh - 26, 4, fill=1, stroke=0)
        c.setStrokeColor(colors.HexColor("#93C5FD"))
        c.setLineWidth(1)
        c.line(bx + bw/2, by + 8, bx + bw/2 - 4, by + bh - 26 + 8)
        c.line(bx + 8, by + bh//2 - 5, bx + bw - 8, by + bh//2 - 5)

        # Arrow
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 22)
        c.drawCentredString(pw/2, ph - 360, "→")

        # Solution label
        c.setFillColor(colors.HexColor("#10B981"))
        c.roundRect(pw/2 - 80, ph - 390, 160, 24, 6, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(pw/2, ph - 379, "Solution: LinguaBridge Extension")

        # Metadata box
        c.setFillColor(colors.HexColor("#1E3A8A"))
        c.roundRect(30, 40, pw - 60, 80, 8, fill=1, stroke=0)

        meta = [
            ("Student", "Individual Assignment"),
            ("Course", "Soft Skills for Digital & AI Engineers"),
            ("Deadline", "11 / 05 / 2026"),
            ("Platform", "Google Classroom"),
        ]
        col_w = (pw - 80) / 2
        for i, (k, v) in enumerate(meta):
            col = i % 2
            row = i // 2
            x = 50 + col * col_w
            y = 100 - row * 28
            c.setFillColor(colors.HexColor("#93C5FD"))
            c.setFont("Helvetica-Bold", 8)
            c.drawString(x, y, k.upper() + ":")
            c.setFillColor(WHITE)
            c.setFont("Helvetica", 9)
            c.drawString(x, y - 12, v)

def section_header(title, step=None):
    items = []
    label = f"Step {step}  •  {title}" if step else title
    tbl = Table([[Paragraph(label, ST["section_title"])]], colWidths=[W - 4*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), BLUE),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("LEFTPADDING", (0,0), (-1,-1), 12),
        ("RIGHTPADDING", (0,0), (-1,-1), 12),
        ("ROUNDEDCORNERS", [6]),
    ]))
    items.append(Spacer(1, 14))
    items.append(tbl)
    items.append(Spacer(1, 8))
    return items

def info_box(text, color=LIGHT_BLUE, text_color="#1E40AF"):
    style = ParagraphStyle("ib", fontSize=10, leading=15,
        fontName="Helvetica", textColor=colors.HexColor(text_color),
        backColor=color, leftIndent=10, rightIndent=10,
        spaceBefore=2, spaceAfter=6, borderPad=6)
    tbl = Table([[Paragraph(text, style)]], colWidths=[W - 4*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), color),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("LEFTPADDING", (0,0), (-1,-1), 12),
        ("RIGHTPADDING", (0,0), (-1,-1), 12),
        ("ROUNDEDCORNERS", [6]),
        ("BOX", (0,0), (-1,-1), 1, colors.HexColor(text_color)),
    ]))
    return tbl

def bullet_list(items_list, symbol="•"):
    items = []
    for item in items_list:
        items.append(Paragraph(f"{symbol}  {item}", ST["bullet"]))
    return items

# ─── Fishbone Diagram ──────────────────────────────────────────────────────────
class FishboneDiagram(Flowable):
    def __init__(self, width=500, height=260):
        Flowable.__init__(self)
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height
        cx = w * 0.5
        cy = h * 0.5

        # Background
        c.setFillColor(LIGHT_GRAY)
        c.roundRect(0, 0, w, h, 8, fill=1, stroke=0)

        # Title
        c.setFillColor(DARK)
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(w/2, h - 16, "Fishbone (Cause & Effect) Diagram")

        # Spine
        spine_start = 40
        spine_end = w - 110
        c.setStrokeColor(DARK)
        c.setLineWidth(2.5)
        c.line(spine_start, cy, spine_end, cy)

        # Arrow head
        c.setFillColor(DARK)
        c.setStrokeColor(DARK)
        pts = [spine_end, cy, spine_end - 10, cy + 6, spine_end - 10, cy - 6]
        p = c.beginPath()
        p.moveTo(spine_end, cy)
        p.lineTo(spine_end - 10, cy + 6)
        p.lineTo(spine_end - 10, cy - 6)
        p.close()
        c.drawPath(p, fill=1, stroke=0)

        # Effect box
        c.setFillColor(RED)
        c.roundRect(w - 105, cy - 22, 100, 44, 6, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 7.5)
        c.drawCentredString(w - 55, cy + 8, "AI tools")
        c.drawCentredString(w - 55, cy - 2, "inaccessible to")
        c.drawCentredString(w - 55, cy - 12, "non-English speakers")

        # Bones: (x_pos_fraction, label, causes, top=True)
        bones = [
            (0.22, "Training Data", ["~55% internet is English", "Dialect data missing", "Low-resource languages\nunderrepresented"], True),
            (0.42, "Business Priority", ["Big markets = English first", "ROI focus on rich markets", "Arabic support = afterthought"], True),
            (0.62, "Technical Barriers", ["Unicode/RTL text issues", "No Arabic NLP tools", "Complex script handling"], True),
            (0.28, "Awareness", ["Users don't know alternatives", "No local advocacy groups", "No community feedback"], False),
            (0.50, "Resources", ["Costly to build datasets", "Few dialect AI researchers", "No gov investment"], False),
        ]

        for (xf, label, causes, top) in bones:
            bx = spine_start + xf * (spine_end - spine_start)
            angle_len = 55 if top else -55
            tip_y = cy + angle_len
            c.setStrokeColor(BLUE)
            c.setLineWidth(1.5)
            c.line(bx, cy, bx - 10, tip_y)

            # Label box
            lx = bx - 10
            ly = tip_y + (6 if top else -18)
            c.setFillColor(BLUE)
            c.roundRect(lx - 38, ly, 76, 14, 4, fill=1, stroke=0)
            c.setFillColor(WHITE)
            c.setFont("Helvetica-Bold", 7)
            c.drawCentredString(lx, ly + 5, label)

            # Sub-causes
            for i, cause in enumerate(causes):
                sub_x = lx - 30 + i * 0 
                offset = (i - 1) * 18
                sub_y = tip_y + (28 + i * 16 if top else -(28 + i * 16))
                c.setStrokeColor(GRAY)
                c.setLineWidth(0.8)
                c.line(lx, tip_y + (14 if top else -14), lx + offset - 12, sub_y + (0 if top else 8))
                c.setFillColor(DARK)
                c.setFont("Helvetica", 6.5)
                lines = cause.split("\n")
                for li, ln in enumerate(lines):
                    c.drawCentredString(lx + offset - 12, sub_y - li * 8 + (0 if top else 0), ln)

        # Legend
        c.setFillColor(BLUE)
        c.roundRect(5, 5, 8, 8, 2, fill=1, stroke=0)
        c.setFillColor(DARK)
        c.setFont("Helvetica", 7)
        c.drawString(16, 7, "Main cause")
        c.setStrokeColor(GRAY)
        c.setLineWidth(0.8)
        c.line(80, 9, 94, 9)
        c.setFillColor(DARK)
        c.drawString(97, 7, "Sub-cause")
        c.setFillColor(RED)
        c.roundRect(150, 5, 8, 8, 2, fill=1, stroke=0)
        c.setFillColor(DARK)
        c.drawString(161, 7, "Effect (Problem)")


# ─── 5 Whys Diagram ────────────────────────────────────────────────────────────
class FiveWhysDiagram(Flowable):
    def __init__(self, width=500, height=210):
        Flowable.__init__(self)
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height

        c.setFillColor(LIGHT_GRAY)
        c.roundRect(0, 0, w, h, 8, fill=1, stroke=0)
        c.setFillColor(DARK)
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(w/2, h - 16, "5 Whys Analysis")

        steps = [
            ("Problem", "AI tools don't work\nwell in Arabic/French", DARK, WHITE),
            ("Why 1?", "Training data is\nmostly English", BLUE, WHITE),
            ("Why 2?", "Internet content is\n~55% English", colors.HexColor("#2563EB"), WHITE),
            ("Why 3?", "Tech companies are\nbased in English-\nspeaking countries", colors.HexColor("#1D4ED8"), WHITE),
            ("Why 4?", "No economic pressure\nto build for other\nlanguages", colors.HexColor("#1E40AF"), WHITE),
            ("Root\nCause", "No representation\nof non-English users\nin AI development", RED, WHITE),
        ]

        n = len(steps)
        box_w = (w - 40 - (n-1)*12) / n
        box_h = 90
        start_x = 20
        y = h/2 - box_h/2 - 5

        for i, (tag, text, bg, fg) in enumerate(steps):
            bx = start_x + i * (box_w + 12)
            c.setFillColor(bg)
            c.roundRect(bx, y, box_w, box_h, 6, fill=1, stroke=0)
            c.setFillColor(fg)
            c.setFont("Helvetica-Bold", 7.5)
            c.drawCentredString(bx + box_w/2, y + box_h - 14, tag)
            c.setStrokeColor(colors.HexColor("#FFFFFF") if bg != DARK else colors.HexColor("#555"))
            c.setLineWidth(0.5)
            c.line(bx + 8, y + box_h - 18, bx + box_w - 8, y + box_h - 18)
            c.setFont("Helvetica", 7)
            lines = text.split("\n")
            for li, ln in enumerate(lines):
                c.drawCentredString(bx + box_w/2, y + box_h - 32 - li*11, ln)

            # Arrow between boxes
            if i < n - 1:
                ax = bx + box_w + 2
                c.setStrokeColor(GRAY)
                c.setLineWidth(1.2)
                c.line(ax, y + box_h/2, ax + 8, y + box_h/2)
                # Arrow head
                p = c.beginPath()
                p.moveTo(ax + 10, y + box_h/2)
                p.lineTo(ax + 6, y + box_h/2 + 4)
                p.lineTo(ax + 6, y + box_h/2 - 4)
                p.close()
                c.setFillColor(GRAY)
                c.drawPath(p, fill=1, stroke=0)

        # Root cause label
        last_bx = start_x + (n-1) * (box_w + 12)
        c.setFillColor(RED)
        c.setFont("Helvetica-Bold", 7)
        c.setFillColor(RED)
        c.drawCentredString(last_bx + box_w/2, y - 12, "★ Root Cause Identified")


# ─── How It Works Diagram ───────────────────────────────────────────────────────
class HowItWorksDiagram(Flowable):
    def __init__(self, width=500, height=160):
        Flowable.__init__(self)
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height

        c.setFillColor(LIGHT_GRAY)
        c.roundRect(0, 0, w, h, 8, fill=1, stroke=0)
        c.setFillColor(DARK)
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(w/2, h - 16, "How LinguaBridge Works — Step by Step")

        steps = [
            ("1", "User types\nprompt in\nArabic/French", BLUE),
            ("2", "Extension\ndetects\nlanguage", colors.HexColor("#7C3AED")),
            ("3", "Translates to\nEnglish for\nthe AI", ORANGE),
            ("4", "AI generates\nEnglish\nresponse", GREEN),
            ("5", "Extension\ntranslates back\nto user's language", BLUE),
            ("6", "User reads\nresponse in\ntheir language", colors.HexColor("#10B981")),
        ]

        n = len(steps)
        box_w = 68
        box_h = 72
        gap = (w - 40 - n * box_w) / (n - 1)
        y = h/2 - box_h/2 - 6

        for i, (num, text, bg) in enumerate(steps):
            bx = 20 + i * (box_w + gap)

            # Shadow effect (flat)
            c.setFillColor(colors.HexColor("#D1D5DB"))
            c.roundRect(bx+2, y-2, box_w, box_h, 6, fill=1, stroke=0)

            c.setFillColor(bg)
            c.roundRect(bx, y, box_w, box_h, 6, fill=1, stroke=0)

            # Number circle
            c.setFillColor(WHITE)
            c.circle(bx + box_w/2, y + box_h - 14, 9, fill=1, stroke=0)
            c.setFillColor(bg)
            c.setFont("Helvetica-Bold", 8)
            c.drawCentredString(bx + box_w/2, y + box_h - 18, num)

            c.setFillColor(WHITE)
            c.setFont("Helvetica", 7)
            lines = text.split("\n")
            for li, ln in enumerate(lines):
                c.drawCentredString(bx + box_w/2, y + box_h - 34 - li * 10, ln)

            # Arrow
            if i < n - 1:
                ax = bx + box_w + 2
                mid_y = y + box_h/2
                c.setStrokeColor(GRAY)
                c.setLineWidth(1)
                c.line(ax, mid_y, ax + gap - 4, mid_y)
                p = c.beginPath()
                p.moveTo(ax + gap - 2, mid_y)
                p.lineTo(ax + gap - 8, mid_y + 4)
                p.lineTo(ax + gap - 8, mid_y - 4)
                p.close()
                c.setFillColor(GRAY)
                c.drawPath(p, fill=1, stroke=0)

        # Label
        c.setFillColor(GRAY)
        c.setFont("Helvetica-Oblique", 7.5)
        c.drawCentredString(w/2, 8, "The entire process happens automatically in under 2 seconds")


# ─── Comparison Table ──────────────────────────────────────────────────────────
def comparison_table():
    headers = ["Criteria", "Solution A: Translation Layer\n(LinguaBridge Extension)", "Solution B: Retrain AI Models\nfor Arabic/French"]
    rows = [
        ["Cost", "Very low — free to build\nand free for users", "Extremely high — millions\nof dollars required"],
        ["Time to implement", "3–6 months by a small team", "3–5 years of research"],
        ["Who can build it", "A small startup or student\ndeveloper team", "Only large AI companies\n(Google, Meta, etc.)"],
        ["Impact", "Immediate — works with\nany existing AI tool", "Long-term — needs years\nbefore users benefit"],
        ["Accuracy", "Good — depends on\ntranslation quality", "Excellent — native-level\nunderstanding"],
        ["Dialect support", "Moderate (Darija needs\nextra training data)", "Full potential if done right"],
        ["Risk", "Low — proven technology", "High — may still miss\nlocal dialects"],
        ["Best for", "RIGHT NOW — quick\npractical fix", "Future — ideal long-term\nvision"],
    ]

    col_widths = [3.5*cm, 7.5*cm, 7.5*cm]
    table_data = []

    # Header
    header_row = []
    for h in headers:
        header_row.append(Paragraph(h, ST["table_header"]))
    table_data.append(header_row)

    for i, row in enumerate(rows):
        tr = []
        for j, cell in enumerate(row):
            style = ParagraphStyle("tc", fontSize=8.5, leading=12,
                fontName="Helvetica-Bold" if j == 0 else "Helvetica",
                textColor=DARK if j == 0 else DARK)
            tr.append(Paragraph(cell, style))
        table_data.append(tr)

    tbl = Table(table_data, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(TableStyle([
        # Header
        ("BACKGROUND", (0,0), (-1,0), BLUE),
        ("TEXTCOLOR", (0,0), (-1,0), WHITE),
        ("ALIGN", (0,0), (-1,0), "CENTER"),
        # First column
        ("BACKGROUND", (0,1), (0,-1), LIGHT_GRAY),
        ("FONTNAME", (0,1), (0,-1), "Helvetica-Bold"),
        # Alternating rows
        *[("BACKGROUND", (1, i), (-1, i), colors.HexColor("#EBF5FF") if i % 2 == 0 else WHITE)
          for i in range(1, len(rows)+1)],
        # Winner column
        ("BACKGROUND", (1,-1), (1,-1), colors.HexColor("#D1FAE5")),
        # Grid
        ("GRID", (0,0), (-1,-1), 0.5, BORDER_GRAY),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("ROUNDEDCORNERS", [4]),
    ]))
    return tbl


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(BLUE)
    canvas.rect(0, 0, W, 22, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont("Helvetica", 8)
    canvas.drawCentredString(W/2, 7, f"AI Tools Accessibility for Non-English Speakers  •  Soft Skills for Digital & AI Engineers  •  Page {doc.page}")
    canvas.restoreState()


# ─── BUILD ─────────────────────────────────────────────────────────────────────
def build():
    path = "/home/claude/ProblemSolving_Assignment.pdf"
    doc = SimpleDocTemplate(path, pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=2*cm, bottomMargin=2*cm)

    story = []

    # ── COVER ──
    story.append(CoverPage())
    story.append(PageBreak())

    # ── STEP 1: Problem Selection ──
    story += section_header("Problem Selection", 1)
    story.append(Paragraph(
        "The problem I chose is: <b>AI tools are not accessible to people who do not speak English.</b>",
        ST["body"]))
    story.append(Spacer(1, 6))
    story.append(info_box(
        "🌍  Real example: A student in Tunisia tries to use ChatGPT or Claude in Arabic (Darija) "
        "or French. The answers are often wrong, incomplete, or the tool simply does not understand "
        "the dialect at all. The same question asked in English gives a much better answer."))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "This is a real and growing problem. As AI tools become part of education, work, and daily "
        "life, people who do not speak English are being left behind — not because they are less "
        "capable, but because the tools were not designed with them in mind.", ST["body"]))

    # ── STEP 2: Problem Definition ──
    story += section_header("Problem Definition", 2)

    story.append(Paragraph("<b>What exactly is happening?</b>", ST["body_bold"]))
    story.append(Paragraph(
        "Most major AI tools (ChatGPT, Claude, Gemini) were trained mainly on English text from "
        "the internet. As a result, they understand English questions much better than questions "
        "in Arabic, French, or local dialects like Tunisian Darija. Users who type in these "
        "languages get lower quality answers — or no useful answer at all.", ST["body"]))
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>Who is affected?</b>", ST["body_bold"]))
    story += bullet_list([
        "Students and professionals in North Africa, the Middle East, and francophone countries",
        "Elderly people who never learned English but want to use AI assistants",
        "Businesses in developing markets trying to use AI tools for their work",
        "Approximately 5.4 billion people whose native language is not English",
    ])
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>Why is it a problem?</b>", ST["body_bold"]))
    story.append(Paragraph(
        "AI is becoming a tool for learning, healthcare, business, and daily decisions. "
        "If it only works well in English, it creates a two-tier world: those who benefit from AI "
        "and those who are excluded from it — simply because of the language they speak.", ST["body"]))
    story.append(Spacer(1, 10))

    # Classification table
    story.append(Paragraph("<b>Information Classification</b>", ST["body_bold"]))
    story.append(Spacer(1, 4))
    class_data = [
        [Paragraph("Category", ST["table_header"]),
         Paragraph("Examples", ST["table_header"])],
        [Paragraph("✅  Facts\n(verifiable)", ParagraphStyle("f", fontSize=8.5, fontName="Helvetica-Bold", textColor=GREEN)),
         Paragraph("• ~55% of internet content is in English (W3Techs, 2024)\n"
                   "• ChatGPT supports 50+ languages but quality varies significantly\n"
                   "• Over 400 million people speak Arabic as a first language", ST["small"])],
        [Paragraph("🔶  Assumptions\n(likely true)", ParagraphStyle("a", fontSize=8.5, fontName="Helvetica-Bold", textColor=ORANGE)),
         Paragraph("• Most AI companies prioritize English because that is where most paying users are\n"
                   "• Arabic dialect support (Darija, Levantine, etc.) is much weaker than Modern Standard Arabic\n"
                   "• Non-English users receive lower quality outputs even for similar questions", ST["small"])],
        [Paragraph("💭  Opinions\n(subjective)", ParagraphStyle("o", fontSize=8.5, fontName="Helvetica-Bold", textColor=BLUE)),
         Paragraph("• AI companies should be required to support local languages\n"
                   "• Language inequality in AI is as serious as any other form of digital divide\n"
                   "• Governments should fund multilingual AI research", ST["small"])],
    ]
    class_tbl = Table(class_data, colWidths=[4*cm, 14.5*cm - 4*cm])
    class_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), BLUE),
        ("BACKGROUND", (0,1), (0,1), colors.HexColor("#D1FAE5")),
        ("BACKGROUND", (0,2), (0,2), colors.HexColor("#FEF3C7")),
        ("BACKGROUND", (0,3), (0,3), colors.HexColor("#EBF5FF")),
        ("GRID", (0,0), (-1,-1), 0.5, BORDER_GRAY),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]))
    story.append(class_tbl)

    # ── STEP 3: Problem Analysis ──
    story.append(PageBreak())
    story += section_header("Problem Analysis", 3)

    story.append(Paragraph(
        "I used two analysis methods to understand this problem from different angles: "
        "the <b>5 Whys</b> method to trace the root cause, and a <b>Fishbone diagram</b> to "
        "map all contributing factors.", ST["body"]))
    story.append(Spacer(1, 8))

    story.append(Paragraph("<b>Method 1 — 5 Whys</b>", ST["body_bold"]))
    story.append(Spacer(1, 6))
    story.append(FiveWhysDiagram(width=W - 4*cm, height=200))
    story.append(Spacer(1, 8))

    whys = [
        ("Problem", "AI tools do not work well in Arabic or French"),
        ("Why 1?", "Because their training data is mostly in English"),
        ("Why 2?", "Because most internet content (~55%) is written in English"),
        ("Why 3?", "Because most major tech companies are based in English-speaking countries"),
        ("Why 4?", "Because there was no economic pressure to build AI for other languages first"),
        ("Root Cause", "Non-English speakers had no representation or voice in AI development decisions"),
    ]
    for tag, text in whys:
        color = RED if "Root" in tag else BLUE
        story.append(Paragraph(f"<b>{tag}:</b>  {text}", ParagraphStyle("w",
            fontSize=9.5, leading=14, fontName="Helvetica",
            textColor=color if "Root" in tag else DARK,
            leftIndent=8 if "Root" not in tag else 0,
            spaceAfter=3)))
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>Method 2 — Fishbone (Cause & Effect) Diagram</b>", ST["body_bold"]))
    story.append(Spacer(1, 6))
    story.append(FishboneDiagram(width=W - 4*cm, height=250))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "The fishbone diagram shows that the problem has <b>five main causes</b>: "
        "biased training data, business priorities focused on English markets, technical barriers "
        "with non-Latin scripts, lack of user awareness, and absence of funding and resources "
        "for non-English AI research.", ST["body"]))

    # ── STEP 4: Constraints ──
    story += section_header("Constraints Identification", 4)

    constraints = [
        ("⚙️  Technical", BLUE, [
            "AI models need huge amounts of text data to learn a language well — dialect data is very rare",
            "Arabic script reads right-to-left, which many tools do not handle correctly",
            "Tunisian Darija mixes Arabic, French, and Tamazight — no standard written form exists",
            "Browser extensions can only translate text, not voice or images",
        ]),
        ("⚖️  Ethical", colors.HexColor("#7C3AED"), [
            "Automatic translation may lose cultural meaning or nuance",
            "Users must trust that their text is handled privately",
            "There is a risk of over-simplifying complex cultural concepts",
        ]),
        ("💰  Economic", ORANGE, [
            "Retraining large AI models costs millions of dollars",
            "Companies have no short-term financial reason to invest in smaller language markets",
            "Users in developing countries often cannot afford paid AI subscriptions",
        ]),
        ("👥  Social & Cultural", GREEN, [
            "Many people are unaware that better AI access is even possible for them",
            "Trust in technology is lower in communities with limited digital literacy",
            "Dialect differences mean one solution does not work for all Arabic speakers",
        ]),
    ]

    for icon_label, color, items in constraints:
        lbl_tbl = Table([[
            Paragraph(icon_label, ParagraphStyle("cl", fontSize=10, fontName="Helvetica-Bold",
                textColor=WHITE))
        ]], colWidths=[W - 4*cm])
        lbl_tbl.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,-1), color),
            ("TOPPADDING", (0,0), (-1,-1), 5),
            ("BOTTOMPADDING", (0,0), (-1,-1), 5),
            ("LEFTPADDING", (0,0), (-1,-1), 10),
            ("ROUNDEDCORNERS", [4]),
        ]))
        story.append(lbl_tbl)
        story += bullet_list(items)
        story.append(Spacer(1, 6))

    # ── STEP 5: Solutions ──
    story.append(PageBreak())
    story += section_header("Proposed Solutions", 5)

    story.append(Paragraph(
        "I propose two possible solutions to this problem. Both are realistic, but they work "
        "on different timescales and require different levels of effort.", ST["body"]))
    story.append(Spacer(1, 8))

    # Solution A
    sol_a_tbl = Table([[
        Paragraph("Solution A — LinguaBridge Browser Extension  ⭐ Recommended", 
                  ParagraphStyle("sa", fontSize=10, fontName="Helvetica-Bold", textColor=WHITE))
    ]], colWidths=[W - 4*cm])
    sol_a_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), GREEN),
        ("TOPPADDING", (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("LEFTPADDING", (0,0), (-1,-1), 10),
        ("ROUNDEDCORNERS", [5]),
    ]))
    story.append(sol_a_tbl)
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "A free browser extension that works as a smart translator between the user and any AI tool. "
        "When a user types a question in Arabic or French, the extension automatically translates it "
        "to English before sending it to the AI. The AI's English response is then translated back "
        "to the user's language — all in under 2 seconds, invisibly.", ST["body"]))
    story.append(Spacer(1, 4))
    adv_a = ["Free and available immediately — no need to change the AI tool", 
             "Works with any existing AI platform (ChatGPT, Claude, Gemini...)",
             "Can be built and released within a few months",
             "Users stay in their language throughout — comfortable and familiar"]
    dis_a = ["Translation quality depends on the translation engine used",
             "May struggle with Darija or highly informal dialect expressions",
             "Does not fix the underlying problem in AI models themselves"]
    tbl_adv = Table([
        [Paragraph("✅  Advantages", ParagraphStyle("av", fontSize=9, fontName="Helvetica-Bold", textColor=GREEN)),
         Paragraph("⚠️  Disadvantages", ParagraphStyle("dv", fontSize=9, fontName="Helvetica-Bold", textColor=ORANGE))],
        ["\n".join(f"• {a}" for a in adv_a), "\n".join(f"• {d}" for d in dis_a)],
    ], colWidths=[(W - 4*cm)/2, (W - 4*cm)/2])
    tbl_adv.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (0,0), colors.HexColor("#D1FAE5")),
        ("BACKGROUND", (1,0), (1,0), colors.HexColor("#FEF3C7")),
        ("GRID", (0,0), (-1,-1), 0.5, BORDER_GRAY),
        ("TOPPADDING", (0,0), (-1,-1), 6), ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING", (0,0), (-1,-1), 8), ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("FONTSIZE", (0,1), (-1,-1), 8.5), ("LEADING", (0,1), (-1,-1), 13),
    ]))
    story.append(tbl_adv)
    story.append(Spacer(1, 10))

    # Solution B
    sol_b_tbl = Table([[
        Paragraph("Solution B — Retrain AI Models Natively in Arabic & French",
                  ParagraphStyle("sb", fontSize=10, fontName="Helvetica-Bold", textColor=WHITE))
    ]], colWidths=[W - 4*cm])
    sol_b_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), GRAY),
        ("TOPPADDING", (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("LEFTPADDING", (0,0), (-1,-1), 10),
        ("ROUNDEDCORNERS", [5]),
    ]))
    story.append(sol_b_tbl)
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "Build entirely new AI models — or significantly retrain existing ones — using large "
        "datasets of Arabic, French, and dialect content. This would give AI tools a native "
        "understanding of these languages, without needing translation at all.", ST["body"]))
    story.append(Spacer(1, 4))
    adv_b = ["Perfect language understanding — no translation errors",
             "Can handle dialects, slang, and cultural context naturally",
             "Solves the root problem, not just the symptoms"]
    dis_b = ["Requires years of research and enormous funding",
             "Only large tech companies have the resources to do this",
             "Users would have to wait years before seeing any benefit"]
    tbl_adv_b = Table([
        [Paragraph("✅  Advantages", ParagraphStyle("av2", fontSize=9, fontName="Helvetica-Bold", textColor=GREEN)),
         Paragraph("⚠️  Disadvantages", ParagraphStyle("dv2", fontSize=9, fontName="Helvetica-Bold", textColor=ORANGE))],
        ["\n".join(f"• {a}" for a in adv_b), "\n".join(f"• {d}" for d in dis_b)],
    ], colWidths=[(W - 4*cm)/2, (W - 4*cm)/2])
    tbl_adv_b.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (0,0), colors.HexColor("#D1FAE5")),
        ("BACKGROUND", (1,0), (1,0), colors.HexColor("#FEF3C7")),
        ("GRID", (0,0), (-1,-1), 0.5, BORDER_GRAY),
        ("TOPPADDING", (0,0), (-1,-1), 6), ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING", (0,0), (-1,-1), 8), ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("FONTSIZE", (0,1), (-1,-1), 8.5), ("LEADING", (0,1), (-1,-1), 13),
    ]))
    story.append(tbl_adv_b)
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>Comparison Table</b>", ST["body_bold"]))
    story.append(Spacer(1, 4))
    story.append(comparison_table())
    story.append(Spacer(1, 10))

    story.append(info_box(
        "⭐  Best Choice: Solution A — LinguaBridge Extension\n\n"
        "Solution A is the best choice for right now. It can be built quickly, costs almost nothing, "
        "and immediately helps millions of users who currently struggle with AI tools. "
        "It does not require waiting for large companies to act. A small team of developers "
        "— even university students — could build it. Solution B is the ideal long-term vision, "
        "but it is not realistic in the short term.",
        color=colors.HexColor("#D1FAE5"), text_color="#065F46"))

    # ── STEP 6: Implementation ──
    story.append(PageBreak())
    story += section_header("Implementation Plan", 6)

    story.append(Paragraph("<b>How it works — visual overview</b>", ST["body_bold"]))
    story.append(Spacer(1, 6))
    story.append(HowItWorksDiagram(width=W - 4*cm, height=150))
    story.append(Spacer(1, 12))

    # Implementation details table
    impl_data = [
        [Paragraph("Area", ST["table_header"]), Paragraph("Details", ST["table_header"])],
        [Paragraph("What needs to be built", ParagraphStyle("ib", fontSize=9, fontName="Helvetica-Bold", textColor=DARK)),
         Paragraph("A browser extension (for Chrome/Firefox) that reads what the user types in an "
                   "AI chat box, translates it to English using a free translation API, sends it "
                   "to the AI, and translates the response back. All of this happens automatically.", ST["small"])],
        [Paragraph("Resources needed", ParagraphStyle("ib2", fontSize=9, fontName="Helvetica-Bold", textColor=DARK)),
         Paragraph("• 2–3 software developers (or motivated students)\n"
                   "• Free translation APIs: Google Translate API or LibreTranslate (open source)\n"
                   "• A computer to code and test on — no expensive servers needed\n"
                   "• 3–6 months of part-time development work", ST["small"])],
        [Paragraph("Expected impact", ParagraphStyle("ib3", fontSize=9, fontName="Helvetica-Bold", textColor=DARK)),
         Paragraph("• Immediate access to high-quality AI responses for Arabic & French speakers\n"
                   "• Estimated to benefit 400M+ Arabic speakers and 300M+ French speakers\n"
                   "• Reduces the digital gap between English and non-English users\n"
                   "• Could be adopted by schools, universities, and government offices", ST["small"])],
        [Paragraph("Possible challenges", ParagraphStyle("ib4", fontSize=9, fontName="Helvetica-Bold", textColor=DARK)),
         Paragraph("• Translation of Darija dialect may still be imperfect at first\n"
                   "• Users need to install and trust the extension\n"
                   "• AI platforms could change their interface, requiring updates\n"
                   "• Maintaining the tool long-term requires ongoing developer support", ST["small"])],
        [Paragraph("How to grow it", ParagraphStyle("ib5", fontSize=9, fontName="Helvetica-Bold", textColor=DARK)),
         Paragraph("• Release as open source so the community can improve it\n"
                   "• Collect user feedback to improve dialect support over time\n"
                   "• Partner with Tunisian/Arab universities to gather dialect training data\n"
                   "• Apply for EU or UNESCO digital inclusion grants for funding", ST["small"])],
    ]
    impl_tbl = Table(impl_data, colWidths=[4.5*cm, W - 4*cm - 4.5*cm])
    impl_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), BLUE),
        ("BACKGROUND", (0,1), (0,-1), LIGHT_GRAY),
        ("GRID", (0,0), (-1,-1), 0.5, BORDER_GRAY),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]))
    story.append(impl_tbl)
    story.append(Spacer(1, 14))

    # Closing statement
    story.append(info_box(
        "In summary: LinguaBridge is a small tool that can make a big difference. "
        "It does not require billions of dollars or years of research. It uses existing technology "
        "in a smart way to bridge the gap between people and AI — today, not in ten years. "
        "The digital world should speak every language. This is one step in that direction.",
        color=LIGHT_BLUE, text_color="#1E40AF"))

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print("Done:", path)

build()
