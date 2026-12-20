Despliegue:
1. Descarga el archivo `.ttf` de Montserrat Black y colócalo en el directorio del proyecto.
2. Crea un entorno virtual con el que ejecutar la aplicación `python3 -m venv .venv`
3. Instala las dependencias `pip install -r requirements.txt`
4. Crea un archivo `.env` con las variables `USERNAME_DEV` `PASSWORD_DEV` (o alternativas para otros entornos). Alternativamente, elimina las líneas que hacen referencia a estas variables de entorno, teniendo en cuenta que esto hará que no se publiquen los resultados.
5. Modifica la ruta en `hayAhoraFutbol.sh` y en la referencia de dentro del código a donde se encuentra la fuente de texto para usar la ruta completa.
6. Ejecútalo desde terminal, mediante python, el script, o con crontab.