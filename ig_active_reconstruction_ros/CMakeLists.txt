cmake_minimum_required(VERSION 3.8)
project(ig_active_reconstruction_ros)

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
find_package(rclcpp REQUIRED)
find_package(ig_active_reconstruction_msgs REQUIRED)
find_package(ig_active_reconstruction REQUIRED)
find_package(movements REQUIRED)

# Create library
file(GLOB ${PROJECT_NAME}_CODE_BASE
  "src/code_base/*.cpp"
)

add_library(${PROJECT_NAME} STATIC
  ${${PROJECT_NAME}_CODE_BASE}
)

target_include_directories(${PROJECT_NAME} PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include>
)

ament_target_dependencies(${PROJECT_NAME}
  rclcpp
  ig_active_reconstruction_msgs
  ig_active_reconstruction
  movements
)

# Executables
add_executable(basic_view_planner
  src/ros_nodes/basic_view_planner.cpp
)

target_include_directories(basic_view_planner PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include>
)

target_link_libraries(basic_view_planner
  ${PROJECT_NAME}
)

ament_target_dependencies(basic_view_planner
  rclcpp
  ig_active_reconstruction_msgs
  ig_active_reconstruction
  movements
)

add_executable(simple_viewspace_module
  src/ros_nodes/simple_viewspace_module.cpp
)

target_include_directories(simple_viewspace_module PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include>
)

target_link_libraries(simple_viewspace_module
  ${PROJECT_NAME}
)

ament_target_dependencies(simple_viewspace_module
  rclcpp
  ig_active_reconstruction_msgs
  ig_active_reconstruction
  movements
)

# Install targets
install(TARGETS
  ${PROJECT_NAME}
  basic_view_planner
  simple_viewspace_module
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
  rclcpp
  ig_active_reconstruction_msgs
  ig_active_reconstruction
  movements
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
