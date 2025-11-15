#!/usr/bin/env python3
"""Launch file for octomap_world_representation node."""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """Generate launch description for octomap_world_representation."""
    return LaunchDescription([
        Node(
            package='ig_active_reconstruction_octomap',
            executable='octomap_world_representation',
            name='octomap_world_representation',
            output='screen',
            parameters=[{
                # Octree configuration
                'resolution_m': 0.01,
                'occupancy_threshold': 0.5,
                'hit_probability': 0.7,
                'miss_probability': 0.4,
                'clamping_threshold_min': 0.12,
                'clamping_threshold_max': 0.97,

                # PCL input configuration
                'world_frame_name': 'world',
                'use_bounding_box': True,
                'bounding_box_min_point_m/x': -0.6,
                'bounding_box_min_point_m/y': -0.6,
                'bounding_box_min_point_m/z': -0.01,
                'bounding_box_max_point_m/x': 0.6,
                'bounding_box_max_point_m/y': 0.6,
                'bounding_box_max_point_m/z': 0.6,
                'max_sensor_range_m': 1.5,

                # Occlusion calculation configuration
                'occlusion_update_dist_m': 0.3,

                # Raycaster configuration
                'img_width_px': 480,
                'img_height_px': 752,
                'camera/fx': 448.1008985853343,
                'camera/fy': 448.1008985853343,
                'camera/cx': 376.5,
                'camera/cy': 240.5,
                'max_ray_depth_m': 1.5,

                'raycasting/resolution_x': 0.1,
                'raycasting/resolution_y': 0.1,
                'raycasting/min_x_perc': 0.25,
                'raycasting/min_y_perc': 0.25,
                'raycasting/max_x_perc': 0.75,
                'raycasting/max_y_perc': 0.75,

                # Information gain config
                'ig/p_unknown_prior': 0.5,
                'ig/p_unknown_upper_bound': 0.8,
                'ig/p_unknown_lower_bound': 0.2,
                'ig/voxels_in_void_ray': 100,
            }],
        )
    ])
