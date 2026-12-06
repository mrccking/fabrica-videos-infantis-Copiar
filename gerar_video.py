
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
os.makedirs("output", exist_ok=True)
os.makedirs("cenas", exist_ok=True)

font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font = ImageFont.truetype(font_path, 52)
small = ImageFont.truetype(font_path, 32)

historias = [
    "Era uma vez um coelhinho chamado Lupi.",
    "Um dia, Lupi encontrou uma estrelinha perdida.",
    "Com carinho, ele ajudou a estrelinha a voltar para o ceu."
]

titulos = [
    "A aventura de Lupi!",
    "Uma estrelinha perdida",
    "A amizade ilumina o mundo!"
]

def criar_cena(i, titulo):
    img = Image.new("RGB", (W, H), (130, 205, 250))
    d = ImageDraw.Draw(img)

    # Ceu e sol
    d.ellipse((980, 65, 1130, 215), fill=(255, 220, 80))
    d.ellipse((100, 100, 260, 160), fill="white")
    d.ellipse((180, 80, 340, 160), fill="white")

    # Colinas
    d.ellipse((-200, 400, 750, 1000), fill=(100, 195, 110))
    d.ellipse((500, 390, 1500, 1000), fill=(70, 170, 100))

    # Flores
    for x in range(120, 1150, 180):
        d.ellipse((x, 560, x+25, 585), fill=(255, 220, 80))
        d.ellipse((x+15, 550, x+40, 575), fill=(255, 130, 170))

    # Coelhinho Lupi
    x, y = 610, 370
    d.ellipse((x-70, y-90, x-15, y+20), fill="white")
    d.ellipse((x+15, y-90, x+70, y+20), fill="white")
    d.ellipse((x-55, y-65, x-30, y+5), fill=(255, 180, 190))
    d.ellipse((x+30, y-65, x+55, y+5), fill=(255, 180, 190))
    d.ellipse((x-90, y-10, x+90, y+165), fill="white")
    d.ellipse((x-65, y-105, x+65, y+35), fill="white")
    d.ellipse((x-35, y-55, x-20, y-35), fill="black")
    d.ellipse((x+20, y-55, x+35, y-35), fill="black")
    d.ellipse((x-12, y-25, x+12, y-8), fill=(240, 120, 150))

    # Estrelinha
    if i > 0:
        sx, sy = 870, 330
        d.polygon([
            (sx, sy-65), (sx+18, sy-20),
            (sx+65, sy-15), (sx+30, sy+15),
            (sx+42, sy+60), (sx, sy+35),
            (sx-42, sy+60), (sx-30, sy+15),
            (sx-65, sy-15), (sx-18, sy-20)
        ], fill=(255, 225, 70))

    # Titulo
    box = d.textbbox((0, 0), titulo, font=font)
    tw = box[2] - box[0]
    d.rounded_rectangle(
        (W//2-tw//2-35, 35, W//2+tw//2+35, 120),
        radius=25, fill=(255, 255, 255)
    )
    d.text((W//2, 75), titulo, fill=(65, 75, 130),
           font=font, anchor="mm")

    img.save(f"cenas/cena{i}.png")

for i, titulo in enumerate(titulos):
    criar_cena(i, titulo)

# Criar narracao
texto = " ".join(historias)

subprocess.run([
    "espeak-ng", "-v", "pt-br", "-s", "145",
    "-w", "output/narracao.wav", texto
], check=True)

# Animar cada cena
for i in range(3):
    subprocess.run([
        "ffmpeg", "-y",
        "-loop", "1", "-framerate", "30",
        "-i", f"cenas/cena{i}.png",
        "-vf",
        "zoompan=z='min(zoom+0.0005,1.08)':d=180:s=1280x720:fps=30,format=yuv420p",
        "-frames:v", "180",
        "-c:v", "libx264",
        f"cenas/video{i}.mp4"
    ], check=True)

# Unir cenas
with open("cenas/lista.txt", "w") as f:
    for i in range(3):
        f.write(f"file 'video{i}.mp4'\n")

subprocess.run([
    "ffmpeg", "-y",
    "-f", "concat", "-safe", "0",
    "-i", "cenas/lista.txt",
    "-c", "copy",
    "cenas/video_completo.mp4"
], check=True)

# Adicionar narracao
subprocess.run([
    "ffmpeg", "-y",
    "-i", "cenas/video_completo.mp4",
    "-i", "output/narracao.wav",
    "-map", "0:v:0", "-map", "1:a:0",
    "-c:v", "copy", "-c:a", "aac",
    "-shortest", "-movflags", "+faststart",
    "output/aventura_do_lupi.mp4"
], check=True)

print("VIDEO CRIADO COM SUCESSO!")
