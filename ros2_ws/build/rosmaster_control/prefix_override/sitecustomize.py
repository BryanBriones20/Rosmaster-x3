import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/pi/mi_proyecto_ros/ros2_ws/install/rosmaster_control'
