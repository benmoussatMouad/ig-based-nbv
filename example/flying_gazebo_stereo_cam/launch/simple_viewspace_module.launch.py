#!/usr/bin/env python3
"""Launch file for simple_viewspace_module node."""

from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution


def generate_launch_description():
    """Generate launch description for simple_viewspace_module."""
    viewspace_file = PathJoinSubstitution([
        FindPackageShare('flying_gazebo_stereo_cam'),
        'config',
        'dome_48_views.txt'
    ])

    return LaunchDescription([
        Node(
            package='ig_active_reconstruction_ros',
            executable='simple_viewspace_module',
            name='flying_gazebo_stereo_cam_viewspace_module',
            output='screen',
            parameters=[{
                'viewspace_file_path': viewspace_file,
            }],
        )
    ])
