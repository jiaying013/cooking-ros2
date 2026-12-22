import rclpy
from rclpy.node import Node
from turtlesim_msgs.msg import Pose

class PoseListener(Node):
    def __init__(self):
        super().__init__("pose_listener")
        self.create_subscription(
            Pose, "/turtle1/pose", self.pose_callback, 10 #(queue sizebuffer)
            )

    def pose_callback(self, msg: Pose):  #method needs inputs self + msg (of type Pose)
        self.get_logger().info(
            f"x={msg.x:.2f}, y={msg.y:.2f}, thetha={msg.theta:.2f}",
            throttle_duration_sec = 0.5
        )

def main(args=None):
    rclpy.init(args=args)
    node = PoseListener()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()