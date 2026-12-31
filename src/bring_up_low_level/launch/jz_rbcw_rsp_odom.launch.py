import os
import yaml

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
import launch_ros.actions
from launch_ros.actions import Node
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # The following 'my_package_name' should be changed to the
    # package name in your robot workspace that will contain
    # your own yaml configuration file.
    #
    # Also the 'motor_driver.yaml' should be changed to the yaml
    # configuration file name in your robot package. The example
    # launch file here assumes that your configuration file will
    # be under the 'config' directory within the my_package_name
    # folder.
    #
    # The name 'ros2_roboclaw_driver'
    # here will point to this workspace and its example configuration
    # file which is unlikely to work out-of-the-box for your hardware
    # so it is expected that your will also create a yaml file to
    # match your hardware. See the README file for more information.

    my_package_name = 'ros2_roboclaw_driver'
    configFilePath = os.path.join(
        get_package_share_directory(my_package_name),
        'config',
        'motor_driver.yaml'
    )

    # Extract the relevant configuration parameters from the yaml file.
    # Doing it this way allows you, for example, to include the configuration
    # parameters in a larger yaml file that also provides parameters for
    # other packages. See the example yaml file provided and the README
    # file for more information.

    with open(configFilePath, 'r') as file:
        configParams = yaml.safe_load(
            file)['motor_driver_node']['ros__parameters']


    # add rsp description
    xacro_file_path = PathJoinSubstitution([
            FindPackageShare('robot_interface'),
            'urdf',
            'roboclaw.urdf.xacro'
        ])
    
    robot_description = {"robot_description": Command(['xacro ', xacro_file_path])}

    odom_config_file_path = os.path.join(
        get_package_share_directory("odom_to_tf_ros2"), "config", "odom_to_tf.yaml"
    )

    ld = LaunchDescription()

    robot_state_pub_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[robot_description],
        remappings=[],
        output="both",
    )

    # The 'emulate_tty' here helps colorize the log output to the console
    motor_driver_node = Node(
        emulate_tty=True,
        executable='ros2_roboclaw_driver_node',
        package='ros2_roboclaw_driver',
        parameters=[configParams],
        # prefix=['xterm -e gdb -ex run --args'],
        respawn=True,
        output='screen')
    
    odom_to_tf_node = Node(
        package="odom_to_tf_ros2",
        executable="odom_to_tf",
        name="odom_to_tf",
        output="screen",
        parameters=[odom_config_file_path],
        remappings=[],
    )
    
    ld.add_action(robot_state_pub_node)
    ld.add_action(motor_driver_node)
    ld.add_action(odom_to_tf_node)
    return ld
