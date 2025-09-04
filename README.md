# Rosmaster X3

Este repositorio contiene el **workspace de ROS 2** desarrollado para controlar el robot **Rosmaster X3** utilizando un mando de **PS4**.  
Aquí se documenta el procedimiento completo seguido para la implementación del proyecto.

---

## Configuración de la Raspberry Pi 5

Para la implementación del proyecto se utilizó una **Raspberry Pi 5**, que actuará como la unidad central de procesamiento del robot.  
El primer paso consiste en preparar la tarjeta microSD con el sistema operativo.

### 1. Instalación de Raspberry Pi Imager

Existen dos formas principales de instalar el Imager, dependiendo del sistema operativo desde donde se realice la preparación de la microSD:

#### 🔹 En Windows
1. Ir a la página oficial de [Raspberry Pi Imager](https://www.raspberrypi.com/software/).  
2. Descargar el instalador para Windows.  
3. Ejecutar el archivo `.exe` y seguir el asistente de instalación.

#### 🔹 En Ubuntu (desde la terminal)
En distribuciones basadas en Ubuntu/Debian se puede instalar con:
```bash
sudo apt update
sudo apt install rpi-imager
```
una vez instalado el imager se puede abrir ejecutando : 
```
rpi-imager
```
