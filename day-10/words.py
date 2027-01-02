from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps


def bold_mono(size):
    # Mac, Linux / Google Colab, Windows, then Pillow's own font
    for name, index in [("Menlo.ttc", 1), ("DejaVuSansMono-Bold.ttf", 0), ("consolab.ttf", 0)]:
        try:
            return ImageFont.truetype(name, size, index=index)
        except OSError:
            pass
    return ImageFont.load_default(size)


def photo_to_words(photo, word, size=110):
    gray = Image.open(photo).convert("L")
    detail = ImageChops.subtract(gray, gray.filter(ImageFilter.GaussianBlur(28)), 1, 128)
    light = ImageOps.autocontrast(gray, 1).point(lambda v: int(30 + 225 * (v / 255) ** 0.75))
    picture = ImageChops.add(light, detail, 1, -128)
    rows = int(size * picture.height / picture.width * 20 / 32)
    picture = picture.resize((size, rows), Image.LANCZOS)
    font = bold_mono(30)
    page = Image.new("RGB", (size * 20, rows * 32), (8, 10, 18))
    draw = ImageDraw.Draw(page)
    for y in range(rows):
        for x in range(size):
            v = min(255, int((picture.getpixel((x, y)) / 255) ** 1.25 * 285))
            letter = word[(y * size + x) % len(word)]
            draw.text((x * 20, y * 32), letter, font=font, fill=(v, int(v * 0.86), int(v * 0.62)))
    page.save("words.png")
