import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # Declare launch arguments
    config_file_roboclaw_arg = DeclareLaunchArgument(
        'config_file_roboclaw',
        default_value=PathJoinSubstitution([
            FindPackageShare('roboclaw_driver'),
            'config',
            'motor_driver.yaml'
        ]),
        description='Path to the configuration file'
    )

    # RoboClaw driver node
    roboclaw_driver_node = Node(
        package='roboclaw_driver',
        executable='roboclaw_driver_node',
        name='roboclaw_driver',
        parameters=[
            LaunchConfiguration('config_file_roboclaw')
        ],
        #remappings=[('/odom', '/sigyn/wheel_odom')
        #],
        output='screen',
        emulate_tty=True
    )
       # imu driver node

    config_file_imu_arg = DeclareLaunchArgument(
        'config_file_imu',
        default_value=PathJoinSubstitution([
            FindPackageShare('bno08x_driver'),
            'config',
            'bno085_i2c.yaml'
        ]),
        description='Path to the configuration file'
    )

       # Imu driver node
    imu_driver_node = Node(
        package='bno08x_driver',
        executable='bno08x_driver',
        name='bno08x_driver',
        parameters=[
            LaunchConfiguration('config_file_imu')
        ],
        output='screen',
        emulate_tty=True
    )

        # lidar driver node

    '''
    Parameter Description:
    ---
    - Set laser scan directon: 
    1. Set counterclockwise, example: {'laser_scan_dir': True}
    2. Set clockwise,        example: {'laser_scan_dir': False}
    - Angle crop setting, Mask data within the set angle range:
    1. Enable angle crop fuction:
        1.1. enable angle crop,  example: {'enable_angle_crop_func': True}
        1.2. disable angle crop, example: {'enable_angle_crop_func': False}
    2. Angle cropping interval setting:
    - The distance and intensity data within the set angle range will be set to 0.
    - angle >= 'angle_crop_min' and angle <= 'angle_crop_max' which is [angle_crop_min, angle_crop_max], unit is degress.
        example:
        {'angle_crop_min': 135.0}
        {'angle_crop_max': 225.0}
        which is [135.0, 225.0], angle unit is degress.
    '''

  # LDROBOT LiDAR publisher node
    ldlidar_node = Node(
        package='ldlidar_ros2',
        executable='ldlidar_ros2_node',
        name='ldlidar_publisher_ld19',
        output='screen',
        parameters=[
         {'product_name': 'LDLiDAR_LD19'},
         {'laser_scan_topic_name': 'scan'},
        {'point_cloud_2d_topic_name': 'pointcloud2d'},
        {'frame_id': 'base_laser'},
        {'port_name': '/dev/serial/by-id/usb-Silicon_Labs_CP2102_USB_to_UART_Bridge_Controller_0001-if00-port0'},
      #  {'port_name': '/dev/serial/by-id/usb-10c4_ea60_0001-if00-port0'},
        {'serial_baudrate': 230400},
        {'laser_scan_dir': True},
        {'enable_angle_crop_func': False},
        {'angle_crop_min': 135.0},  # unit is degress
        {'angle_crop_max': 225.0},  # unit is degress
        {'range_min': 0.02}, # unit is meter
        {'range_max': 12.0}   # unit is meter
      ]
    )

  # base_link to base_laser tf node
    base_link_to_laser_tf_node = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='base_link_to_base_laser_ld19',
        arguments=['0','0','0.18','0','0','0','base_link','base_laser']
    )

    

    return LaunchDescription([
        config_file_roboclaw_arg,
        roboclaw_driver_node,
        config_file_imu_arg,
        imu_driver_node,
        ldlidar_node,
        #base_link_to_laser_tf_node
    ])
