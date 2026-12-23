from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='twist_stamper',
            executable='twist_unstamper',
            remappings=[
                ('cmd_vel_in', 'cmd_vel_stamped'),
                ('cmd_vel_out', '/diffbot_base_controller/cmd_vel_unstamped'),
            ],
        ),
    ])
