#!/usr/bin/env python3
"""Launch file for stereo_image_proc node."""

from launch import LaunchDescription
from launch_ros.actions import Node, SetParameter


def generate_launch_description():
    """Generate launch description for stereo_image_proc."""
    return LaunchDescription([
        # Note: stereo_image_proc in ROS2 may have different parameters
        # This needs verification against ROS2 stereo_image_proc package
        SetParameter(name='stereo_image_proc/camera_frame', value='cam_pos'),

        Node(
            package='stereo_image_proc',
            executable='stereo_image_proc',
            name='stereo_image_proc',
            namespace='camera',
            output='screen',
            parameters=[{
                'speckle_size': 490,
                'disparity_range': 128,
            }],
        )
    ])
