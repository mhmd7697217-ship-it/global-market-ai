import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1080, 1920
NAVY = (10, 18, 34)
WHITE = (245, 247, 250)
TEAL = (88, 220, 190)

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
    image = Image.new("RGB", (WIDTH, HEIGHT), NAVY)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((48, 60, WIDTH-48, HEIGHT-60), radius=42,
                           outline=(42, 69, 91), width=4)
    draw.text((WIDTH//2, 170), "GLOBAL MARKET AI", font=_font(42, True),
              fill=TEAL, anchor="mm")
    draw.line((120, 245, WIDTH-120, 245), fill=(42, 69, 91), width=3)
    draw.text((WIDTH//2, 430), title[:100], font=_font(64, True),
              fill=WHITE, anchor="mm", direction="rtl", align="center")
    excerpt = script[:330]
    draw.rounded_rectangle((85, 680, WIDTH-85, 1350), radius=32, fill=(18, 34, 54))
    draw.multiline_text((WIDTH//2, 1015), excerpt, font=_font(40), fill=WHITE,
                        anchor="mm", direction="rtl", align="center", spacing=22)
    draw.text((WIDTH//2, 1510), "ذهب • عملات • أسهم • طاقة • أصول رقمية",
              font=_font(30), fill=TEAL, anchor="mm", direction="rtl")
    draw.text((WIDTH//2, 1640), "محتوى تثقيفي — ليس توصية استثمارية",
              font=_font(29), fill=(190, 201, 214), anchor="mm", direction="rtl")
    image_path = Path(output_path).with_suffix(".png")
    image.save(image_path)
    command = [
        "ffmpeg", "-y", "-loop", "1", "-i", str(image_path), "-i", str(audio_path),
        "-c:v", "libx264", "-tune", "stillimage", "-c:a", "aac", "-b:a", "128k",
        "-pix_fmt", "yuv420p", "-shortest", "-r", "30", "-vf", "scale=1080:1920",
        str(output_path)
    ]
    subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
