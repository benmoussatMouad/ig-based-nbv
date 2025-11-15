#!/usr/bin/env python3
"""Launch file for Gazebo simulation with flying stereo camera."""

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution
from launch_ros.parameter_descriptions import ParameterValue
from launch.substitutions import Command


def generate_launch_description():
    """Generate launch description for Gazebo simulation."""

    # Paths
    pkg_gazebo_ros = FindPackageShare('gazebo_ros')
    pkg_flying_cam = FindPackageShare('flying_gazebo_stereo_cam')

    world_file = PathJoinSubstitution([pkg_flying_cam, 'model', 'world.sdf'])
    xacro_file = PathJoinSubstitution([pkg_flying_cam, 'model', 'flying_stereo_cam.xacro'])

    # Process xacro to get robot description
    robot_description = ParameterValue(
        Command(['xacro ', xacro_file]),
        value_type=str
    )

    return LaunchDescription([
        # Set use_sim_time parameter globally
        SetEnvironmentVariable('use_sim_time', 'true'),

        # Launch Gazebo with empty world
        # Note: In ROS2, gazebo_ros package structure has changed
        # This may need adjustment based on your Gazebo version (Classic vs. Ignition/Gazebo)
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                PathJoinSubstitution([pkg_gazebo_ros, 'launch', 'gazebo.launch.py'])
            ]),
            launch_arguments={
                'world': world_file,
                'gui': 'true',
                'use_sim_time': 'true',
            }.items()
        ),

        # Publish robot description
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': robot_description,
                'use_sim_time': True,
            }]
        ),

        # Spawn robot in Gazebo
        # Note: In ROS2 Humble+, use 'ros2 run gazebo_ros spawn_entity.py'
        Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            name='spawn_robot',
            output='screen',
            arguments=[
                '-entity', 'flying_stereo_cam',
                '-topic', 'robot_description',
                '-x', '0',
                '-y', '-1',
                '-z', '0.4',
                '-R', '0',
                '-P', '0',
                '-Y', '1.570796327',
            ],
        ),

        # Include stereo processing
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                PathJoinSubstitution([pkg_flying_cam, 'launch', 'stereo_processing.launch.py'])
            ])
        ),

        # Include viewspace module
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                PathJoinSubstitution([pkg_flying_cam, 'launch', 'simple_viewspace_module.launch.py'])
            ])
        ),
    ])
