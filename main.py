from PIL import ImageFont, ImageDraw, Image
from atproto import Client, models
from dotenv import load_dotenv
import requests
import os

load_dotenv()

res = requests.get('https://hayahora.futbol/estado/blocked-any.txt')
blocked_ips = int(res.text.count('.')/3)

if blocked_ips >= 10:
    def create_image(size, bg_color, message, font, font_color):
        ww, hh = size
        image = Image.new('RGB', size, bg_color)
        draw = ImageDraw.Draw(image)
        _, _, w, h = draw.textbbox((0, 0), message, font=font)
        draw.text(((ww-w)/2, (hh-h)/2), message, font=font, fill=font_color)
        return image

    myFont = ImageFont.truetype(str(os.getenv('HAF_PATH'))+'Montserrat-Black.ttf', 175)
    myMessage = f'{blocked_ips}'
    myImage = create_image((600, 400), '#0F0F0F', myMessage, myFont, '#F0F0F0')
    myImage.save('image.png', "PNG")

    with open("image.png", "rb") as f:
        img = f.read()

    aspect_ratio = models.AppBskyEmbedDefs.AspectRatio(width=600, height=400)

    client = Client()
    client.login(os.getenv('USERNAME_DEV'), os.getenv('PASSWORD_DEV'))
    print(client.send_image(
        text=f'Direcciones IP actualmente bloqueadas: {blocked_ips}',
        image=img,
        image_aspect_ratio=aspect_ratio,
        image_alt=f'Direcciones IP actualmente bloqueadas: {blocked_ips}',
    ))

if os.path.isfile("image.png"):
    os.remove("image.png")