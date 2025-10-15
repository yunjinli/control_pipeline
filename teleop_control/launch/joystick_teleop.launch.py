from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, TimerAction
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
from launch.substitutions import PythonExpression
import os

def generate_launch_description():
    # ---------- config paths ----------
    joy_teleop_config = os.path.join(
        get_package_share_directory('teleop_control'),
        'config',
        'joy_teleop.yaml'
    )

    # ---------- joy args ----------
    joy_arg = DeclareLaunchArgument(
        'joy_config',
        default_value=joy_teleop_config,
        description='Path to the joy teleop config file'
    )

    device_port_arg = DeclareLaunchArgument(
        'device_port',
        default_value='/dev/xmc1100',
        description='Serial port for the joy_to_steer device. Leave empty to disable joy nodes.'
    )

    device_port = LaunchConfiguration('device_port')
    joy_condition = IfCondition(PythonExpression(["'", device_port, "' != ''"]))

    # ---------- joy nodes ----------
    joy_node = Node(
        package='joy',
        executable='joy_node',
        name='joy_node',
        parameters=[LaunchConfiguration('joy_config')],
        # condition=joy_condition
    )

    joy_to_steer_node = Node(
        package='teleop_control',
        executable='joy_to_steer',
        name='joy_to_steer',
        parameters=[{'device_port': device_port}],
        condition=joy_condition
    )

    return LaunchDescription([
        joy_arg, device_port_arg, joy_node, joy_to_steer_node
        ])
