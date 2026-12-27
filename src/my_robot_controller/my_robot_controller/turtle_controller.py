import rclpy
from rclpy.node import Node
from turtlesim_msgs.msg import Pose             #sub
from geometry_msgs.msg import Twist             #pub
from turtlesim_msgs.srv import SetPen
from functools import partial           #pass extra info into callback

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

        self.previous_x = 0
        self.near_wall = False
        self.r, self.g, self.b, self.width = 179, 184, 255, 3

    def pose_callback(self, pose: Pose):
        cmd = Twist()

        near_wall = pose.x > 9.0 or pose.x < 2.0 or pose.y > 9.0 or pose.y < 2.0
        #preventing wall collisions (x=0, y=0, x=11.09, y=11.09)
        if near_wall:
            cmd.linear.x = 1.0
            cmd.angular.z = 0.9
        else:
            cmd.linear.x = 5.0      #floats
            cmd.angular.z = 0.0
        
        self.cmd_vel_publisher.publish(cmd)

        if near_wall and not self.near_wall:
            self.near_wall = True               #initialise for when moving away
            self.get_logger().info("Pen up!")
            self.call_set_pen_service(self.r, self.g, self.b, self.width, 1) #pen off
        elif not near_wall and self.near_wall:
            self.near_wall = False
            self.get_logger().info("Pen back!")
            self.call_set_pen_service(self.r, self.g, self.b, self.width, 0)

        

        if pose.x > 5.5 and self.previous_x <= 5.5: 
            self.get_logger().info("Set colour to red!")
            self.call_set_pen_service(255, 0, 0, 3, int(self.near_wall))
            self.previous_x = pose.x
        elif pose.x <= 5.5 and self.previous_x > 5.5:
            self.get_logger().info("Set colour to green!")
            self.call_set_pen_service(0, 255, 0, 3, int(self.near_wall))
            self.previous_x = pose.x

    #call service
    def call_set_pen_service(self, r, g, b, width, off):
        self.r, self.g, self.b, self.width = r, g, b, width
        client = self.create_client(SetPen, '/turtle1/set_pen')
        while not client.wait_for_service(1.0):                #wait until service avail in turtlesim
            self.get_logger().warn("Waiting for service...")
        
        request = SetPen.Request()
        request.r = r
        request.g = g
        request.b = b
        request.width = width
        request.off = off

        future = client.call_async(request)
        future.add_done_callback(partial(self.callback_set_pen))

    def callback_set_pen(self, future):     #callback when serive replies
        try:
            response = future.result()
        except Exception as e:
            self.get_logger().error("Service call failed %r" % (e,))



def main(args=None):
    rclpy.init(args=args)
    node = AntiCollision()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()