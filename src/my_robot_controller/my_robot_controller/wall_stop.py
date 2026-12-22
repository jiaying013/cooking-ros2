import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim_msgs.msg import Pose

class WallStop(Node):
    def __init__(self):
        super().__init__('wall_stop')

        self.cmd_pub = self.create_publisher(
            Twist, "/turtle1/cmd_vel", 10       #publishes to Twist
        )

        self.create_subscription(
            Pose, "/turtle1/pose", self.pose_callback, 10   #subscribes to Pose
        )
        self.stopped = False

    def pose_callback(self, msg: Pose):
        cmd = Twist()
        if msg.x < 9.0:
            cmd.linear.x = 1.5
        elif not self.stopped:
            self.stopped = True
            self.get_logger().info(f"Stopped at x = {msg.x:.2f}")
        self.cmd_pub.publish(cmd)



def main(args=None):
    rclpy.init(args=args)
    node = WallStop()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()