
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

WIDTH, HEIGHT = 1080, 1920
NAVY = (8, 15, 30)
WHITE = (245, 247, 250)
GOLD = (235, 190, 75)
TEAL = (65, 210, 180)

def _font(size, bold=False):
    names = [
        "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for name in names:
        if Path(name).exists():
            return ImageFont.truetype(name, size)
    return ImageFont.load_default()

def make_video(title, script, audio_path, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    image_path = output_path.with_suffix(".png")
    image = Image.new("RGB", (WIDTH, HEIGHT), NAVY)
    draw = ImageDraw.Draw(image)

    # خلفية متدرجة
    for y in range(HEIGHT):
        shade = int(12 + 15 * y / HEIGHT)
        draw.line((0, y, WIDTH, y), fill=(7, shade, shade + 15))

    # إطار وعلامة القناة
    draw.rounded_rectangle(
        (38, 45, WIDTH-38, HEIGHT-45),
        radius=38, outline=(55, 80, 105), width=4
    )
    draw.text(
        (WIDTH//2, 135), "GLOBAL MARKET AI",
        font=_font(42, True), fill=GOLD, anchor="mm"
    )
    draw.line((100, 215, WIDTH-100, 215), fill=GOLD, width=3)

    # زخرفة رسم بياني
    points = []
    for i in range(12):
        x = 90 + i * 82
        y = 330 + int(90 * math.sin(i * 0.8)) + (i % 3) * 35
        points.append((x, y))
    draw.line(points, fill=TEAL, width=7, joint="curve")

    # العنوان
    draw.text(
        (WIDTH//2, 560), title[:100],
        font=_font(65, True), fill=WHITE,
        anchor="mm", direction="rtl", align="center"
    )

    # نص الخبر
    draw.rounded_rectangle(
        (75, 760, WIDTH-75, 1370),
        radius=32, fill=(19, 34, 57),
        outline=(55, 80, 105), width=3
    )
    excerpt = script[:400]
    draw.multiline_text(
        (WIDTH//2, 1060), excerpt,
        font=_font(38), fill=WHITE,
        anchor="mm", direction="rtl",
        align="center", spacing=24
    )

    draw.text(
        (WIDTH//2, 1480),
        "الذهب • الدولار • الأسهم • النفط • العملات الرقمية",
        font=_font(29), fill=GOLD,
        anchor="mm", direction="rtl"
    )
    draw.text(
        (WIDTH//2, 1600),
        "تابع أهم تطورات الأسواق العالمية",
        font=_font(34, True), fill=TEAL, anchor="mm"
    )
    draw.text(
        (WIDTH//2, 1700),
        "محتوى تثقيفي — ليس توصية استثمارية",
        font=_font(27), fill=(190, 201, 214), anchor="mm"
    )

    image.save(image_path)

    command = [
        "ffmpeg", "-y",
        "-loop", "1", "-i", str(image_path),
        "-i", str(audio_path),
        "-vf", "scale=1080:1920,format=yuv420p",
        "-c:v", "libx264", "-preset", "ultrafast",
        "-tune", "stillimage",
        "-c:a", "aac", "-b:a", "128k",
        "-shortest", "-r", "30",
        "-movflags", "+faststart",
        str(output_path)
    ]

    subprocess.run(
        command, check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE
    )

    image_path.unlink(missing_ok=True)
