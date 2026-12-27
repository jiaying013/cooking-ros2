import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node       

#ros2 launch looks for exactly this function name and runs it.
def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('my_robot_controller'), 'config', 'turtlesim.yaml')

    turtlesim = Node(
        package='turtlesim',
        executable='turtlesim_node',
        name='turtlesim',                 
        parameters=[config],
    )

    controller = Node(
        package='my_robot_controller',
        executable='turtle_controller',     
        name='turtle_controller',
        output='screen',       
    )            

    return LaunchDescription([turtlesim, controller])