import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node


class DaireParam(Node):

    def __init__(self):
        super().__init__('daire_param')
        self.declare_parameter('hiz', 2.0)
        self.declare_parameter('donus_hizi', 1.0)
        self.yayinci = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.create_timer(0.1, self.hareket)

    def hareket(self):
        mesaj = Twist()
        mesaj.linear.x = self.get_parameter('hiz').value
        mesaj.angular.z = self.get_parameter('donus_hizi').value
        self.yayinci.publish(mesaj)


def main(args=None):
    rclpy.init(args=args)
    dugum = DaireParam()
    try:
        rclpy.spin(dugum)
    except KeyboardInterrupt:
        pass
    finally:
        dugum.destroy_node()
        rclpy.try_shutdown()
