# ROS1 to ROS2 Jazzy Migration Notes

## Completed Changes

### Build System
- ✅ All `package.xml` files updated to format 3
- ✅ All `CMakeLists.txt` files converted from catkin to ament_cmake
- ✅ Dependencies updated:
  - `catkin` → `ament_cmake`
  - `roscpp` → `rclcpp`
  - `tf` → `tf2_ros`
  - `message_generation` → `rosidl_default_generators`
  - `message_runtime` → `rosidl_default_runtime`
  - `cmake_modules` → `eigen3_cmake_module`
  - `rosbag` → `rosbag2`

### Messages and Services
- ✅ Message and service definitions are ROS2 compatible (no changes needed)
- ✅ CMake message generation updated to use `rosidl_generate_interfaces`

### Launch Files
- ✅ All XML launch files converted to Python format (.launch.py)
- ✅ Updated 6 launch files:
  - `ig_active_reconstruction_ros/launch/basic_view_planner.launch.py`
  - `ig_active_reconstruction_octomap/launch/octomap_world_representation.launch.py`
  - `example/flying_gazebo_stereo_cam/launch/simple_viewspace_module.launch.py`
  - `example/flying_gazebo_stereo_cam/launch/flying_gazebo_stereo_cam.launch.py`
  - `example/flying_gazebo_stereo_cam/launch/stereo_processing.launch.py`
  - `example/flying_gazebo_stereo_cam/launch/robot_interface.launch.py`
- ✅ Added launch file installation to CMakeLists.txt files
- ⚠️ **Note**: Gazebo integration in ROS2 has changed significantly. The Gazebo-related launch files may need adjustment based on whether you're using Gazebo Classic or Gazebo (formerly Ignition)

## Remaining C++ Code Changes

### Files Requiring Updates (20+ files)

The following files contain ROS1 API calls that need to be updated:

#### Main ROS Nodes
1. `ig_active_reconstruction_ros/src/ros_nodes/basic_view_planner.cpp`
2. `ig_active_reconstruction_ros/src/ros_nodes/simple_viewspace_module.cpp`
3. `ig_active_reconstruction_octomap/src/ros_nodes/octomap_world_representation.cpp`

#### Communication Interfaces
4. `ig_active_reconstruction_ros/src/code_base/world_representation_ros_client_ci.cpp`
5. `ig_active_reconstruction_ros/src/code_base/world_representation_ros_server_ci.inl`
6. `ig_active_reconstruction_ros/src/code_base/views_ros_server_ci.cpp`
7. `ig_active_reconstruction_ros/src/code_base/views_ros_client_ci.cpp`
8. `ig_active_reconstruction_ros/src/code_base/robot_ros_server_ci.cpp`
9. `ig_active_reconstruction_ros/src/code_base/robot_ros_client_ci.cpp`

#### Headers
10-20. Multiple header files in `ig_active_reconstruction_ros/include/` and `ig_active_reconstruction_octomap/include/`

### Required Code Transformations

#### 1. Initialization
```cpp
// ROS1
ros::init(argc, argv, "node_name");
ros::NodeHandle nh;

// ROS2
rclcpp::init(argc, argv);
auto node = std::make_shared<rclcpp::Node>("node_name");
```

#### 2. Logging
```cpp
// ROS1
ROS_INFO("message");
ROS_INFO_STREAM("message " << var);
ROS_ERROR("error");
ROS_WARN("warning");

// ROS2
RCLCPP_INFO(node->get_logger(), "message");
RCLCPP_INFO(node->get_logger(), "message %s", var.c_str());
RCLCPP_ERROR(node->get_logger(), "error");
RCLCPP_WARN(node->get_logger(), "warning");
```

#### 3. Parameters
```cpp
// ROS1
ros_tools::getParam(value, "param_name", default_value);

// ROS2
node->declare_parameter("param_name", default_value);
value = node->get_parameter("param_name").get_value<Type>();
```

#### 4. Services (Client)
```cpp
// ROS1
ros::ServiceClient client = nh.serviceClient<MsgType>("service_name");
MsgType srv;
client.call(srv);

// ROS2
auto client = node->create_client<MsgType>("service_name");
auto request = std::make_shared<MsgType::Request>();
auto result = client->async_send_request(request);
```

#### 5. Services (Server)
```cpp
// ROS1
ros::ServiceServer server = nh.advertiseService("service", callback);

// ROS2
auto server = node->create_service<MsgType>(
    "service",
    std::bind(&Class::callback, this, _1, _2));
```

#### 6. Publishers
```cpp
// ROS1
ros::Publisher pub = nh.advertise<MsgType>("topic", 10);

// ROS2
auto pub = node->create_publisher<MsgType>("topic", 10);
```

#### 7. Subscribers
```cpp
// ROS1
ros::Subscriber sub = nh.subscribe("topic", 10, callback);

// ROS2
auto sub = node->create_subscription<MsgType>(
    "topic", 10,
    std::bind(&Class::callback, this, _1));
```

#### 8. Smart Pointers
```cpp
// ROS1
boost::shared_ptr<Type> ptr = boost::make_shared<Type>();

// ROS2
std::shared_ptr<Type> ptr = std::make_shared<Type>();
```

#### 9. Spinning
```cpp
// ROS1
ros::spin();
ros::spinOnce();

// ROS2
rclcpp::spin(node);
rclcpp::spin_some(node);
```

#### 10. TF
```cpp
// ROS1
#include <tf/transform_listener.h>
tf::TransformListener listener;

// ROS2
#include <tf2_ros/transform_listener.h>
#include <tf2_ros/buffer.h>
tf2_ros::Buffer tf_buffer;
tf2_ros::TransformListener tf_listener(tf_buffer);
```

### Additional Considerations

1. **Message Includes**: Message includes change from:
   ```cpp
   #include <package_name/MessageName.h>  // ROS1
   #include <package_name/msg/message_name.hpp>  // ROS2
   ```

2. **Service Includes**: Service includes change from:
   ```cpp
   #include <package_name/ServiceName.h>  // ROS1
   #include <package_name/srv/service_name.hpp>  // ROS2
   ```

3. **Callback Signatures**: Service callbacks change from:
   ```cpp
   bool callback(Request& req, Response& res)  // ROS1
   void callback(const Request::SharedPtr req, Response::SharedPtr res)  // ROS2
   ```

4. **NodeHandle Removal**: All `ros::NodeHandle` references need to be replaced with `rclcpp::Node` shared pointers

5. **Class Design**: Classes that previously stored a `ros::NodeHandle` should now store a `rclcpp::Node::SharedPtr`

## Build Instructions

Once C++ migration is complete:

```bash
cd /home/user/ig-based-nbv
colcon build --symlink-install
source install/setup.bash
```

## Testing

After migration is complete, the following should be tested:
- [ ] All packages build successfully with colcon
- [ ] Message and service generation works correctly
- [ ] ROS nodes start without errors
- [ ] Service clients can connect to service servers
- [ ] Publishers and subscribers can communicate
- [ ] TF transformations work correctly
- [ ] Parameter loading works as expected

## Priority Order for C++ Updates

1. **High Priority** (Core functionality):
   - `param_loader.hpp` - Used by all ROS nodes
   - Main ROS nodes (3 files)
   - Communication interface base classes

2. **Medium Priority** (Service/Client implementations):
   - ROS client/server communication interfaces

3. **Low Priority** (Supporting files):
   - Template implementations (.inl files)
   - Example code in `example/` directory

## Estimated Effort

- Updating parameter loading system: 2-4 hours
- Updating main ROS nodes: 4-6 hours
- Updating communication interfaces: 6-8 hours
- Testing and debugging: 4-8 hours

**Total estimated effort**: 16-26 hours
