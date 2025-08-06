import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from .Rosmaster_Lib import Rosmaster

class RosmasterDriver(Node):
    def __init__(self):
        super().__init__('rosmaster_driver')
        self.max_speed = 50

        try:
            self.robot = Rosmaster('/dev/ttyUSB0', debug=True)
            self.get_logger().info('✅ Comunicación con Rosmaster X3 establecida.')
        except Exception as e:
            self.get_logger().error(f'❌ Error al conectar con Rosmaster: {e}')
            return

        self.sub_joy = self.create_subscription(Joy, '/joy', self.joy_callback, 10)

    def joy_callback(self, msg: Joy):
        try:
            # -----------------------------
            # VALIDACIÓN DE BOTONES
            # -----------------------------
            if len(msg.buttons) < 8:
                self.get_logger().warn("⚠️ No hay suficientes botones")
                return

            # -----------------------------
            # BOTÓN R2 (índice 7) → BEEP
            # -----------------------------
            if msg.buttons[7] == 1:
                self.robot.set_beep(50)
                self.get_logger().info("🔊 R2 presionado: Buzzer activado")

            # -----------------------------
            # BOTONES DE MOVIMIENTO DIAGONAL
            # -----------------------------
            if msg.buttons[3] == 1:  # Triángulo → noreste
                self.robot.set_motor(self.max_speed, 0, 0, self.max_speed)
                self.get_logger().info("🔺 Triángulo: Diagonal Noreste")
                return
            elif msg.buttons[1] == 1:  # Círculo → sureste
                self.robot.set_motor(0, -self.max_speed, -self.max_speed, 0)
                self.get_logger().info("🟠 Círculo: Diagonal Sureste")
                return
            elif msg.buttons[2] == 1:  # Cuadrado → noroeste
                self.robot.set_motor(-self.max_speed, 0, 0, -self.max_speed)
                self.get_logger().info("🟥 Cuadrado: Diagonal Noroeste")
                return
            elif msg.buttons[0] == 1:  # Equis → suroeste
                self.robot.set_motor(0, self.max_speed, self.max_speed, 0)
                self.get_logger().info("❌ Equis: Diagonal Suroeste")
                return

            # -----------------------------
            # VALIDACIÓN DE EJES
            # -----------------------------
            if len(msg.axes) < 5:
                self.get_logger().warn("⚠️ Ejes insuficientes")
                return

            l3_horizontal = msg.axes[0]  # L3 X
            l3_vertical = msg.axes[1]    # L3 Y
            r3_horizontal = msg.axes[3]  # R3 X

            dpad_horizontal = msg.axes[6] if len(msg.axes) > 6 else 0
            dpad_vertical = msg.axes[7] if len(msg.axes) > 7 else 0

            # -----------------------------
            # PRIORIDAD: D-PAD
            # -----------------------------
            if dpad_horizontal < -0.5:
                self.robot.set_motor(50, -50, -50, 50)
                self.get_logger().info("⬅️ Flecha izquierda: giro horario")
                return
            elif dpad_horizontal > 0.5:
                self.robot.set_motor(-50, 50, 50, -50)
                self.get_logger().info("➡️ Flecha derecha: giro antihorario")
                return
            elif dpad_vertical > 0.5:
                self.robot.set_motor(50, 50, 50, 50)
                self.get_logger().info("⬆️ Flecha arriba: adelante")
                return
            elif dpad_vertical < -0.5:
                self.robot.set_motor(-50, -50, -50, -50)
                self.get_logger().info("⬇️ Flecha abajo: atrás")
                return

            # -----------------------------
            # MOVIMIENTO LATERAL PURO CON L3
            # -----------------------------
            if abs(l3_horizontal) > 0.5 and abs(l3_vertical) < 0.3:
                lateral_speed = int(l3_horizontal * self.max_speed)
                self.robot.set_motor(-lateral_speed, lateral_speed, lateral_speed, -lateral_speed)
                self.get_logger().info(f"↔️ Movimiento lateral puro: {lateral_speed}")
                return

            # -----------------------------
            # MOVIMIENTO ESPECIAL CON R3 X
            # -----------------------------
            if r3_horizontal > 0.5:
                self.robot.set_motor(-50, -50, 50, 50)
                self.get_logger().info("🎮 R3 derecha > 0.5: Giro especial 1")
                return
            elif r3_horizontal < -0.5:
                self.robot.set_motor(50, 50, -50, -50)
                self.get_logger().info("🎮 R3 izquierda < -0.5: Giro especial 2")
                return

            # -----------------------------
            # MOVIMIENTO ESTÁNDAR CON L3 Y + R3 X
            # -----------------------------
            left_speed = int((l3_vertical + r3_horizontal) * self.max_speed)
            right_speed = int((l3_vertical - r3_horizontal) * self.max_speed)

            self.robot.set_motor(left_speed, right_speed, left_speed, right_speed)
            self.get_logger().debug(
                f"L3: ({l3_horizontal:.2f}, {l3_vertical:.2f}) | R3 X: {r3_horizontal:.2f} → "
                f"Motor L={left_speed}, R={right_speed}"
            )

        except Exception as e:
            self.get_logger().error(f'❌ Error en joy_callback: {e}')


def main(args=None):
    rclpy.init(args=args)
    node = RosmasterDriver()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()

