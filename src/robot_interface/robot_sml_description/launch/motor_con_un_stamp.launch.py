from launch import LaunchDescription
from launch.substitutions import Command, PathJoinSubstitution

from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    xacro_file_path = PathJoinSubstitution([
        FindPackageShare('robot_interface'),
        'urdf',
        'roboclaw.urdf.xacro'
    ])

    robot_description = {"robot_description": Command(['xacro ', xacro_file_path])}

    robot_controllers_path = PathJoinSubstitution([
        FindPackageShare("robot_interface"),
        "params",
        "roboclaw_controllers.yaml"
    ])

    ros2_control_node = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[robot_description, robot_controllers_path],
        output="both",
    )
    robot_state_pub_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[robot_description],
        remappings=[],
        output="both",
    )

    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster", "--controller-manager", "/controller_manager"],
        output="both",
    )

    robot_controller_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["diffbot_base_controller", "--controller-manager", "/controller_manager"],
        output="both",
    )
    unstamper_node = Node(
        package='twist_stamper',
        executable='twist_unstamper',
        remappings=[
            ('cmd_vel_in', 'cmd_vel'),
            ('cmd_vel_out', '/diffbot_base_controller/cmd_vel_unstamped'),
        ],
    )   

    nodes = [
        ros2_control_node,
        robot_state_pub_node,
        joint_state_broadcaster_spawner,
        robot_controller_spawner,
        unstamper_node
    ]

    return LaunchDescription(nodes)
