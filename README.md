# module-7
## Proyecto Modulo 7: Acceso a datos en aplicaciones python/django.
> Todos los comandos estan entre comillas. Se deben ejecutar ignorando estas comillas. 
## Prerequisitos
### Git
### Instalar Git en windows 10
1. Descargar la aplicacion desde la pagina oficial de [git](https://git-scm.com/install/windows/).
2. Ejecutar el instalador descargado.
3. Seguir las instrucciones del instalador. (recomendable dejar opciones sin modificar)
### Instalar Git en Debian, Ubuntu, Mint
1. Abrir la consola de Linux.
2. Actualizar el sistema.
    - Ejecutar el comando "sudo apt update".
3. Instalar y verificar Git:
    - Ejecutar el comando "sudo apt-get install git".
    - Ejecutar el comando "git --version".
### Instalar Git en Arch Linux
1. Abrir la consola de Linux.
2. Actualizar el sistema.
    - Ejecutar el comando "sudo pacman -Syu".
3. Instalar y verificar Git:
    - Ejecutar el comando "sudo pacman -S git".
    - Ejecutar el comando "git --version".
### Python
### Instalar Python en windows 10
1. Descargar la aplicacion desde la pagina oficial de [python](https://www.python.org/downloads/windows/).
2. Ejecutar el instalador descargado.
3. En la primera pantalla activar la casilla "Add Python to PATH".
4. Hacer click en la opcion "Install Now".
### Instalar Python en Debian, Ubuntu, Mint
1. Abrir la consola de Linux.
2. Actualizar el sistema.
    - Ejecutar el comando "sudo apt update".
3. Instalar Pyhton, pip y venv:
    - Ejecutar el comando "sudo apt install python3".
    - Ejecutar el comando "python3 --version".
    - Ejecutar el comando "sudo apt install python3-pip python3-venv".
### Instalar Python en Arch Linux
1. Abrir la consola de Linux.
2. Actualizar el sistema.
    - Ejecutar el comando "sudo pacman -Syu".
3. Instalar Pyhton, pip y venv:
    - Ejecutar el comando "sudo pacman -S python".
    - Ejecutar el comando "python3 --version".
    - Ejecutar el comando "pip --version".
#
## Instalacion
1. Abrir consola (bash) en linux o windows (cmd).
2. Crear directorio donde se albergara la aplicacion.
3. Ingresar al directorio creado.
4. Crear y activar entorno virtual:
    - Windows:
        - Ejecutar el comando "python3 -m venv <env_name>".
        - Ejecutar el comando: "<env_name>\Scripts\activate.bat". 
    - Linux:
        - Ejecutar el comando "python -m venv <env_name>".
        - Ejecutar el comando: "source <env_name>/bin/activate".
5. Instalacion de Django (Windows/Linux).
    - Ejecutar el comando "pip install django".
6. Instalacion de librerias.
    - Ejecutar el comando "pip install mysqlclient".
    - Ejecutar el comando "pip install python-dotenv".
7. Clonar repositorio del proyecto.
    - Ejecutar el comando "git clone https://github.com/Sence-Courses/module-7.git".
#
## Configuracion de la aplicacion
1. Creacion de archivo .env
    - Windows:
        - Ejecutar el comando "type nul > .env".
    - Linux:
        - Ejecutar el comando "touch .env".
2. Variables de archivo .env
    - DEPLOYMENT: Tipo de despliegue de la aplicacion. (DEBUG | PRODUCTION)
    - DB_NAME: Nombre de la base de datos.
    - DB_USER: Nombre de usuario.
    - DB_PASSWORD: Password de usuario.
    - DB_HOST: Nombre del host. (ej. 127.0.0.1)
    - DB_PORT: Puerto de la base de datos.
#
## Ejecucion de la aplicacion
1. Ingresar al directorio creado en el proceso de instalacion.
    - Ejecutar el comando "cd alkewallet".
2. Migraciones.
    - Ejecutar el comando "python manage.py makemigrations".
    - Ejecutar el comando "python manage.py migrate".
3. Ejecutar la aplicacion.
    - Ejecutar el comando "python manage.py runserver 8080".
#
## Cerrar aplicacion
1. Dentro de la carpeta del proyecto presionar la combinacion de teclas ctrl+c.
2. Ejecutar el comando "deactivate".