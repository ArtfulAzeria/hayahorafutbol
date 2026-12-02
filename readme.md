Despliegue:
1. Descarga y coloca sobre el directorio del prioyecto el driver de Selenium. Por defecto está pensado para usar [geckodriver](https://github.com/mozilla/geckodriver/releases). SI se fuese a usar otro se ha de modificar el código acorde con las necesidades.
2. Crea tu .env con, al menos, usuario y contraseña USERNAME_PRE PASSWORD_PRE. Equivalente con _DEV para un entorno de pruebas. Además de la variable DELAY (idealmente en 0 por defecto).
3. Ejecuta pip3 install -r requirements.txt para descargar las librerías usadas.
4. Ejecuta el código con un argumento "test" para usar el entorno de pruebas respectivamente. Usa el argumento fdelay+ para sumar 1 al valor de delay.
5. La variable delay cuenta intervalos de 15 minutos desde la última ejecución con post en PRE. Esto lo hace para que no se haga una actualización nueva bajo 1h de una ejecución anterior. Y el aviso de la hora será diferente al usual.
6. Modifica hayAhoraFutbol.sh con la ruta en que se encuentra el archivo main.py para poderlo ejecutar.