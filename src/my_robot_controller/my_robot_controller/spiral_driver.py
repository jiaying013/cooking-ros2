import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Spiral_Driver(Node):
    def __init__(self):
        super().__init__("spiral_driver")

        self.cmd_pub = self.create_publisher(
            Twist, '/turtle1/cmd_vel', 10
        )

        self.speed = 0.2
        self.create_timer(0.1, self.send_cmd)

    def send_cmd(self):
        msg = Twist()
        msg.linear.x = self.speed
        msg.angular.z = 1.0

        self.cmd_pub.publish(msg)
        self.speed = min(self.speed + 0.01, 4.0)



def main (args=None):
    rclpy.init(args=args)
    node = Spiral_Driver()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()