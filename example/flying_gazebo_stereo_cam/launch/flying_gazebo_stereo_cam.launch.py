#!/usr/bin/env python3
"""Launch file for robot_interface and rviz."""

from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution


def generate_launch_description():
    """Generate launch description for robot_interface."""
    rviz_config = PathJoinSubstitution([
        FindPackageShare('flying_gazebo_stereo_cam'),
        'config',
        'bunny.rviz'
    ])

    return LaunchDescription([
        Node(
            package='flying_gazebo_stereo_cam',
            executable='robot_interface',
            name='robot_interface',
            output='screen',
            parameters=[{
                'model_name': 'flying_stereo_cam',
                'camera_frame_name': 'cam_pos',
                'world_frame_name': 'world',
                'sensor_in_topic': '/camera/points2',
                'sensor_out_name': 'world/pcl_input',
            }],
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', rviz_config],
        )
    ])
