# @hayahorafutbol.bot.azeria.dev

Este es el código fuente de [@hayahorafutbol.bot.azeria.dev](https://bsky.app/profile/hayahorafutbol.bot.azeria.dev).

---

## ¿Cómo funciona?
1. El bot extrae los datos ofrecidos por https://hayahora.futbol/estado/blocked-any.txt.
2. Filtra posibles falsos positivos.
3. Pasado este filtro, el bot genera una imagen con el número de IPs bloqueadas y crea una publicación en bluesky.

## Despliegue:
1. Descarga el archivo `.ttf` de Montserrat Black y colócalo en el directorio del proyecto.
2. Crea un entorno virtual con el que ejecutar la aplicación `python3 -m venv .venv`.
3. Instala las dependencias `pip install -r requirements.txt`.
4. Crea un archivo `.env` con las variables `USERNAME_DEV` `PASSWORD_DEV` (o alternativas para otros entornos). Alternativamente, elimina las líneas que hacen referencia a estas variables de entorno, teniendo en cuenta que esto hará que no se publiquen los resultados.
5. En el archivo `.env` incluye la variable `HAF_PATH` con la ruta donde se encuentra el proyecto.
6. Ejecútalo desde terminal, mediante python, el script, o con crontab.
7. En caso de usar crontab carga la variable `HAF_PATH` directamente en la tarea de cron, además de en el archivo `.env`.