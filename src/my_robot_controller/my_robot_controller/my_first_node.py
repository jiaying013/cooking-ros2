import rclpy
from rclpy.node import Node

class MyFirstNode(Node):    #CLASS

    def __init__(self):     #initialise OBJECT, exists only within this class
        super().__init__('my_first_node')   #node's name in graph
        self.counter = 0
        self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):   #METHOD (function belonging to this class)
        self.get_logger().info(f"Hello {self.counter}")
        self.counter += 1

def main(args=None): #function (normal, outside the class)
    rclpy.init(args=args)   #start ROS2
    node = MyFirstNode()    #creates OBJECT (an instance from the class) in main
    rclpy.spin(node)        #loop. Ctrl+C to kill
    node.destroy_node()     #clean up node's publishers/timers
    rclpy.shutdown()


if __name__ == '__main__':
    main()
