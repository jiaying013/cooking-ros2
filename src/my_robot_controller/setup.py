import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'my_robot_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='jiaying013',
    maintainer_email='seahjiaying01@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "first_node = my_robot_controller.my_first_node:main",
            "draw_circle = my_robot_controller.circle_driver:main",
            "pose_listener = my_robot_controller.pose_listener:main",
            "wall_stop = my_robot_controller.wall_stop:main",
            "draw_spiral = my_robot_controller.spiral_driver:main",
            "turtle_controller = my_robot_controller.turtle_controller:main",
        ],
    },
)
