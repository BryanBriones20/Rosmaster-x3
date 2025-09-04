# Rosmaster X3

Este repositorio contiene el **workspace de ROS 2** desarrollado para controlar el robot **Rosmaster X3** utilizando un mando de **PS4**.  
Aquí se documenta el procedimiento completo seguido para la implementación del proyecto.

---

## Configuración de la Raspberry Pi 5

Para la implementación del proyecto se utilizó una **Raspberry Pi 5**, que actuará como la unidad central de procesamiento del robot.  
El primer paso consiste en preparar la tarjeta microSD con el sistema operativo.

### 1. Instalación de Raspberry Pi Imager

Existen dos formas principales de instalar el Imager, dependiendo del sistema operativo desde donde se realice la preparación de la microSD:

#### En Windows
1. Ir a la página oficial de [Raspberry Pi Imager](https://www.raspberrypi.com/software/).  
2. Descargar el instalador para Windows.  
3. Ejecutar el archivo `.exe` y seguir el asistente de instalación.

####  En Ubuntu (desde la terminal)
En distribuciones basadas en Ubuntu/Debian se puede instalar con:
```bash
sudo apt update
sudo apt install rpi-imager
```
una vez instalado el imager se puede abrir ejecutando : 
```
rpi-imager
```
####  Imagen de Ubuntu
1. Ir a la página de Ubuntu para raspberry Pi [Ubuntu para Raspberry Pi](https://ubuntu.com/download/raspberry-pi?utm_source=chatgpt.com).
2. Escojer Ubuntu 24.04.3 Server.
#### Instalación de la imagen
1. Insertar una tarjeta SD de clase 10 en su ordenador.
2. Abrir el Imager de raspberry.
3. En el apartado de **Dispositivo Raspberry Pi** escojer **Raspberry Pi 5**.
4. En el apartado **Sistema Operativo** seleccionar **Usar personalizado**.
5. Dentro del explorador de archivos seleccione el archivo **.img.xz** correspondiente a la imagen de Ubuntu 24.04.3 Server.
6. Luego en almacenamiento seleccionar la memoria SD y luego presionar el botón **siguiente**.
7. Se mostrará un aviso indicando si desea personalizar la configuración, debe de seleccionar la opción **Editar configuración**.
8. En el apartado **General** el nombre de anfitrión ingrese el que usted desee.
9. En el apratado de Usuario y contraseña, también debe de escribir el nombre que le desee dar al dispositivo y la contraseña.
10. En la configuración LAN debe de colocar el normbe de la red a la que usted esta conectado y su contraseña.
11. En el apartado de servicios, habilitar la opción **Activar SSH**.
12. Y en el apartado de **opciones** activar la opción **Expulsar soporte al finalizar**.

##Direccion IP de la raspberry
Para encontrar la dirección IP de la raspberry debe de asegurarse de estar conectado a la red que le configuró en el imager, luego puedo usar una aplicacion para escanear las direcciones IP que tiene su router, en este caso se uso **Advanced IP Scanner** la puedes descargar desde aqui [Advanced IP Scanner](https://www.advanced-ip-scanner.com/es/)

### Conexión mediante SSH
1. En la terminal de su ordenado ejecutar el siguiente comando
   ```
   ssh pi@<Direccion_IP_Raspverry>
   
   ```
2. Luego se le pedirá que ingrese la contraseña que usted configuró desde el imager
   
