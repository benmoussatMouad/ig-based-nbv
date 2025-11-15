cmake_minimum_required(VERSION 3.8)
project(ig_active_reconstruction_octomap)

# Default to C++17
if(NOT CMAKE_CXX_STANDARD)
  set(CMAKE_CXX_STANDARD 17)
  set(CMAKE_CXX_STANDARD_REQUIRED ON)
endif()

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Find dependencies
find_package(ament_cmake REQUIRED)
find_package(movements REQUIRED)
find_package(ig_active_reconstruction REQUIRED)
find_package(rclcpp REQUIRED)
find_package(ig_active_reconstruction_ros REQUIRED)
find_package(ig_active_reconstruction_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(tf2_ros REQUIRED)
find_package(pcl_ros REQUIRED)
find_package(visualization_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(octomap REQUIRED)
find_package(Boost REQUIRED)
find_package(PCL REQUIRED)
find_package(eigen3_cmake_module REQUIRED)
find_package(Eigen3 REQUIRED)

# Create library
file(GLOB ${PROJECT_NAME}_CODE_BASE
  "src/code_base/*.cpp"
  "src/code_base/ig/*.cpp"
)

add_library(${PROJECT_NAME} STATIC
  ${${PROJECT_NAME}_CODE_BASE}
)

target_include_directories(${PROJECT_NAME} PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include>
  ${PCL_INCLUDE_DIRS}
  ${Eigen3_INCLUDE_DIRS}
  ${OCTOMAP_INCLUDE_DIRS}
  ${Boost_INCLUDE_DIRS}
)

ament_target_dependencies(${PROJECT_NAME}
  movements
  ig_active_reconstruction
  rclcpp
  ig_active_reconstruction_ros
  ig_active_reconstruction_msgs
  sensor_msgs
  tf2_ros
  pcl_ros
  visualization_msgs
  geometry_msgs
  std_msgs
)

target_link_libraries(${PROJECT_NAME}
  ${PCL_LIBRARIES}
  ${OCTOMAP_LIBRARIES}
  ${Boost_LIBRARIES}
)

# Executable
add_executable(octomap_world_representation
  src/ros_nodes/octomap_world_representation.cpp
)

target_include_directories(octomap_world_representation PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include>
  ${PCL_INCLUDE_DIRS}
  ${Eigen3_INCLUDE_DIRS}
  ${OCTOMAP_INCLUDE_DIRS}
  ${Boost_INCLUDE_DIRS}
)

target_link_libraries(octomap_world_representation
  ${PROJECT_NAME}
  ${PCL_LIBRARIES}
  ${OCTOMAP_LIBRARIES}
  ${Boost_LIBRARIES}
)

ament_target_dependencies(octomap_world_representation
  movements
  ig_active_reconstruction
  rclcpp
  ig_active_reconstruction_ros
  ig_active_reconstruction_msgs
  sensor_msgs
  tf2_ros
  pcl_ros
  visualization_msgs
  geometry_msgs
  std_msgs
)

# Install targets
install(TARGETS
  ${PROJECT_NAME}
  octomap_world_representation
  EXPORT export_${PROJECT_NAME}
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION lib/${PROJECT_NAME}
)

# Install headers
install(DIRECTORY include/
  DESTINATION include
)

# Install launch files
install(DIRECTORY launch/
  DESTINATION share/${PROJECT_NAME}/launch
  FILES_MATCHING PATTERN "*.launch.py"
)

# Export dependencies
ament_export_targets(export_${PROJECT_NAME} HAS_LIBRARY_TARGET)
ament_export_dependencies(
  movements
  ig_active_reconstruction
  rclcpp
  ig_active_reconstruction_ros
  ig_active_reconstruction_msgs
  sensor_msgs
  tf2_ros
  pcl_ros
  visualization_msgs
  geometry_msgs
  std_msgs
  eigen3_cmake_module
  Eigen3
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
