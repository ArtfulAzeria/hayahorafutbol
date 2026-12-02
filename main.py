from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import FirefoxOptions
from selenium.webdriver.common.by import By
from selenium import webdriver
from atproto import Client, models, client_utils
from PIL import Image
from dotenv import load_dotenv, set_key
import sys
import os

home_dir = os.getenv('./.env')
load_dotenv()

delay = int(str(os.getenv('DELAY')))

### Install gekodriver if not already installed or use another driver.
geckodriver_path = 'geckodriver'
driver_service = webdriver.FirefoxService(executable_path=geckodriver_path)
opts = FirefoxOptions()
opts.add_argument('--width=2560')
opts.add_argument('--height=1440')
opts.add_argument('--headless')
opts.add_argument('--force-dark-mode')
driver = webdriver.Firefox(service=driver_service, options=opts)

### Wait for the page to load fully the stats & title.
driver.get('https://hayahora.futbol/#estado')
timeout = 5
try:
    WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.CLASS_NAME, 'hero-title')))
    WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.CLASS_NAME, 'recharts-surface')))
    print('Page is ready!')
except TimeoutException:
    print('Loading took too much time!')

pageTitle = driver.find_element(By.CLASS_NAME, 'hero-title').text

if 'SÍ' in pageTitle or 'test' in sys.argv[1:]:
    driver.execute_script("""
    var element = document.querySelector(".recharts-brush");
    if (element)
        element.parentNode.removeChild(element);
    """)
    driver.save_screenshot('stats.png')

    img = Image.open('stats.png')
    img_res = img.crop((639, 625, 1907, 962))
    img_res.show()
    img_res.save('stats.png')

    with open('stats.png', 'rb') as f:
        img_data = f.read()

    aspect_ratio = models.AppBskyEmbedDefs.AspectRatio(height=337, width=1268)

    client = Client()

    postText=''
    if 'test' in sys.argv[1:]:
        if 'fdelay+' in sys.argv[1:]:
            delay += 1
            os.environ['DELAY'] = str(delay)

        postText = (
            client_utils.TextBuilder()
            .text(f'Esto es una prueba. #{delay}')
        )
    else:
        delay += 1

        if delay == 4:
            postText = (
                client_utils.TextBuilder()
                .text(
                    '🚨 SÍ\n\nSigue habiendo fútbol.')
            )
        else:
            postText = (
                client_utils.TextBuilder()
                .text(
                    '🚨 SÍ\n\nHay fútbol.Multitud de páginas web legítimas están siendo bloqueadas en España por los principales operadores.')
            )

    if 'test' in sys.argv[1:]:
        client.login(os.getenv('USERNAME_DEV'), os.getenv('PASSWORD_DEV'))

        client.send_image(text=postText,
                          image=img_data,
                          image_alt='Gráfica de IPs bloqueadas',
                          image_aspect_ratio=aspect_ratio)
    else:
        client.login(os.getenv('USERNAME_PRE'), os.getenv('PASSWORD_PRE'))

        if delay == 4:
            os.environ['DELAY'] = '0'
            client.send_image(text=postText,
                              image=img_data,
                              image_alt='Gráfica de IPs bloqueadas',
                              image_aspect_ratio=aspect_ratio)
        elif delay >= 4:
            os.environ['DELAY'] = '0'
            client.send_image(text=postText,
                              image=img_data,
                              image_alt='Gráfica de IPs bloqueadas',
                              image_aspect_ratio=aspect_ratio)



    os.remove('stats.png')
else:
    print('No hay fútbol')

set_key('.env', 'DELAY', os.environ['DELAY'])

driver.close()
driver.quit()
