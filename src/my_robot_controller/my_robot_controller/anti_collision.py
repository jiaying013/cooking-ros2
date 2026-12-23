import rclpy
from rclpy.node import Node
from turtlesim_msgs.msg import Pose          #sub
from geometry_msgs.msg import Twist     #pub

class AntiCollision(Node):
    def __init__(self):
        super().__init__("anti_collision")
        
        #pub
        self.cmd_vel_publisher = self.create_publisher(
            Twist, "/turtle1/cmd_vel", 10)

        #sub
        self.pose_subscriber = self.create_subscription(
            Pose, "/turtle1/pose", self.pose_callback, 10)
        
        self.get_logger().info("Turtle controller has been started.")

    def pose_callback(self, pose: Pose):
        cmd = Twist()

        #preventing wall collisions (x=0, y=0, x=11.09, y=11.09)
        if pose.x > 9.0 or pose.x < 2.0 or pose.y > 9.0 or pose.y < 2.0:
            cmd.linear.x = 1.0
            cmd.angular.z = 0.9
        else:
            cmd.linear.x = 5.0      #floats
            cmd.angular.z = 0.0
        
        self.cmd_vel_publisher.publish(cmd)



def main(args=None):
    rclpy.init(args=args)
    node = AntiCollision()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()