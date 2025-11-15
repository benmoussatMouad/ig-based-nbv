cmake_minimum_required(VERSION 3.8)
project(ig_active_reconstruction_msgs)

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
find_package(rosidl_default_generators REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(std_msgs REQUIRED)

# Generate messages
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/InformationGain.msg"
  "msg/InformationGainRetrievalCommand.msg"
  "msg/InformationGainRetrievalConfig.msg"
  "msg/MovementCostMsg.msg"
  "msg/SubWindow.msg"
  "msg/ViewMsg.msg"
  "msg/ViewSpaceMsg.msg"
  "srv/DeleteViews.srv"
  "srv/InformationGainCalculation.srv"
  "srv/MapMetricCalculation.srv"
  "srv/MovementCostCalculation.srv"
  "srv/MoveToOrder.srv"
  "srv/PclInput.srv"
  "srv/RetrieveData.srv"
  "srv/StringList.srv"
  "srv/ViewRequest.srv"
  "srv/ViewSpaceRequest.srv"
  "srv/ViewSpaceUpdate.srv"
  DEPENDENCIES
    std_msgs
    geometry_msgs
    sensor_msgs
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
