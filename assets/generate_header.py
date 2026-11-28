"""Render the self-hosted Kaimercer GitHub profile banner.

Requires Pillow. Run from the repository root:
    python assets/generate_header.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1280, 320
BG = "#0d1117"
FG = "#e6edf3"
MUTED = "#9da7b3"
ACCENT = "#b7f34a"
LINE = "#21262d"
FONT_DIR = Path("C:/Windows/Fonts")
REGULAR = FONT_DIR / "consola.ttf"
BOLD = FONT_DIR / "consolab.ttf"

image = Image.new("RGB", (WIDTH, HEIGHT), BG)
draw = ImageDraw.Draw(image)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(BOLD if bold else REGULAR), size)


def text(x: int, y: int, value: str, size: int, color: str = FG, bold: bool = False) -> None:
    draw.text((x, y), value, font=font(size, bold), fill=color)


# A restrained terminal-grid texture that survives GitHub's light/dark themes.
for x in range(40, WIDTH, 40):
    draw.line((x, 0, x, HEIGHT), fill="#111820", width=1)
for y in range(40, HEIGHT, 40):
    draw.line((0, y, WIDTH, y), fill="#111820", width=1)
draw.rectangle((0, 0, 8, HEIGHT), fill=ACCENT)
draw.line((48, 34, WIDTH - 48, 34), fill=LINE, width=1)
draw.line((48, HEIGHT - 35, WIDTH - 48, HEIGHT - 35), fill=LINE, width=1)

text(48, 12, "KMR / PROFILE_001", 13, MUTED)
text(WIDTH - 183, 12, "LOCAL-FIRST / OSS", 13, ACCENT)

# Compact monogram; the identity remains readable without a logo dependency.
draw.rectangle((49, 66, 111, 128), outline=ACCENT, width=2)
text(64, 77, "K", 36, ACCENT, True)
text(130, 58, "KAIMERCER", 62, FG, True)
text(132, 130, "AYAAN / AI ENGINEER", 17, MUTED)
text(49, 190, "BUILD SMALL. MEASURE EVERYTHING.", 27, ACCENT, True)
text(50, 236, "Local LLM agents, RAG and MCP tools — with published results.", 17, FG)

# Evidence, not fabricated social proof. Numbers mirror committed benchmark reports.
x0 = 920
draw.rectangle((x0, 67, 1232, 250), fill="#10161d", outline=LINE, width=1)
draw.rectangle((x0, 67, 1232, 98), fill=LINE)
for i, color in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
    draw.ellipse((x0 + 14 + i * 19, 77, x0 + 23 + i * 19, 86), fill=color)
text(x0 + 77, 75, "~/benchmarks", 13, MUTED)
text(x0 + 18, 112, "$ cat results.txt", 14, MUTED)
text(x0 + 18, 140, "csv-agent    97%", 18, FG, True)
text(x0 + 18, 168, "pep-rag      83%", 18, FG, True)
text(x0 + 18, 196, "receipts      7/7", 18, FG, True)
text(x0 + 18, 224, "claims     verified", 14, ACCENT)

text(49, HEIGHT - 28, "PYTHON / TYPESCRIPT / OLLAMA", 13, MUTED)
text(WIDTH - 220, HEIGHT - 28, "OPEN TO AI ROLES ↗", 13, ACCENT)

out = Path(__file__).with_name("header.png")
image.save(out, optimize=True)
print(f"Wrote {out} ({WIDTH}x{HEIGHT}, {out.stat().st_size:,} bytes)")

# A separate mobile composition keeps the wordmark readable rather than
# shrinking the desktop benchmark panel into decorative microtext.
mobile = Image.new("RGB", (720, 240), BG)
draw = ImageDraw.Draw(mobile)
for x in range(40, 720, 40):
    draw.line((x, 0, x, 240), fill="#111820", width=1)
for y in range(40, 240, 40):
    draw.line((0, y, 720, y), fill="#111820", width=1)
draw.rectangle((0, 0, 6, 240), fill=ACCENT)
draw.rectangle((32, 28, 82, 78), outline=ACCENT, width=2)
text(45, 37, "K", 28, ACCENT, True)
text(100, 20, "KAIMERCER", 43, FG, True)
text(102, 72, "AYAAN / AI ENGINEER", 15, MUTED)
text(33, 115, "BUILD SMALL. MEASURE EVERYTHING.", 23, ACCENT, True)
text(34, 154, "Local LLM agents, RAG and MCP tools.", 18, FG)
draw.line((34, 195, 686, 195), fill=LINE, width=1)
text(34, 207, "LOCAL-FIRST / OPEN SOURCE", 13, MUTED)
mobile_out = Path(__file__).with_name("header-mobile.png")
mobile.save(mobile_out, optimize=True)
print(f"Wrote {mobile_out} (720x240, {mobile_out.stat().st_size:,} bytes)")
