import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    yaml_dosyasi = os.path.join(
        get_package_share_directory('launch_py'), 'config', 'kaplumbaga.yaml')

    ogeler = [
        DeclareLaunchArgument('hiz1', default_value='2.0'),
        DeclareLaunchArgument('hiz2', default_value='1.0'),
    ]

    for ns, arguman in (('kt1', 'hiz1'), ('kt2', 'hiz2')):
        hiz = ParameterValue(
            PythonExpression(['float(', LaunchConfiguration(arguman), ')']),
            value_type=float)
        ogeler.append(Node(package='turtlesim', executable='turtlesim_node',
                           namespace=ns, name='turtlesim'))
        ogeler.append(Node(package='launch_py', executable='daire_param',
                           namespace=ns, name='daire_param',
                           parameters=[yaml_dosyasi, {'hiz': hiz}]))

    return LaunchDescription(ogeler)
