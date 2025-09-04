# Rosmaster X3

Este repositorio contiene el **workspace de ROS 2** desarrollado para controlar el robot **Rosmaster X3** utilizando un mando de **PS4**.  
Aquí se documenta el procedimiento completo seguido para la implementación del proyecto.

---

## Configuración de la Raspberry Pi 5

El **Rosmaster X3** incorpora un **módulo de expansión** encargado de gestionar los motores, buzzer, servomotores y otros periféricos.  
Dicho módulo utiliza un **microcontrolador STM32**, el cual ya cuenta con una programación de fábrica para manejar las funciones básicas del robot.

La incorporación de la **Raspberry Pi 5** tiene como objetivo proporcionar **autonomía** al robot, permitiéndole ejecutar tareas de navegación de manera independiente.  
Para este proyecto se instalará **Ubuntu 24.04 Server**, sobre el cual se implementará **ROS 2**, que será la plataforma principal de control y comunicación entre los distintos nodos del sistema.
