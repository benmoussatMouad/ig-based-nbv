#!/usr/bin/env python3
"""Launch file for basic_view_planner node."""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """Generate launch description for basic_view_planner."""
    return LaunchDescription([
        Node(
            package='ig_active_reconstruction_ros',
            executable='basic_view_planner',
            name='basic_view_planner',
            output='screen',
            parameters=[{
                'discard_visited': True,
                'max_visits': -1,
                'cost_weight': 0.0,
                'max_calls': 20,
                'ig_names': [
                    'OcclusionAwareIg',
                    'UnobservedVoxelIg',
                    'RearSideVoxelIg',
                    'RearSideEntropyIg',
                    'ProximityCountIg',
                    'VasquezGomezAreaFactorIg',
                    'AverageEntropyIg'
                ],
                'ig_weights': [0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0],
            }],
        )
    ])
