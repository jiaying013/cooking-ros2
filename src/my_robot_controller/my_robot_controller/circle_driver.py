import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class CircleDriver(Node):
    def __init__(self):
        super().__init__("circle_driver")

        self.cmd_pub = self.create_publisher(
            Twist, "/turtle1/cmd_vel", 10)     
        #creates publisher, that publishes to the ros2 standard cmd_vel (from topic list)
        
        self.create_timer(0.1, self.send_vel_cmd)
        self.get_logger().info("Drawing circle...")

    def send_vel_cmd(self):     #method (function) called every 0.1s
        msg = Twist()
        msg.linear.x = 2.0      #must be floats!!!
        msg.angular.z = 1.0
        self.cmd_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = CircleDriver()
    rclpy.spin(node)        #loop
    
    node.destroy_node()
    rclpy.shutdown()