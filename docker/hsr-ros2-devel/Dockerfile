# General guidelines and recommendations for writing 'Dockerfile':
# https://docs.docker.com/engine/userguide/eng-image/dockerfile_best-practices/

################################################################################

# Inherit from the OpenRoSDE base image of ROS 2 which provides all common tools.
ARG OPENROSDE_BASE_IMAGE=ghcr.io/openrosde/openrosde-base-ros2:main
FROM ${OPENROSDE_BASE_IMAGE}

################################################################################

# Install the Toyota HSR robot ROS 2 dependencies.
# https://github.com/hsr-project

# Gather the dependencies of the robot from the ROS 2 repositories: the controllers, the simulation in Gazebo, the motion planning, and the navigation.
# The packages of Toyota are not released for Lyrical, so the colcon workspace of the platform builds them from the Git submodules of 'ros2/hsr_colcon_ws/src/', pinned by commit.
RUN apt-get update && apt-get install -y --no-install-recommends \
  ros-lyrical-depth-image-proc \
  ros-lyrical-gz-ros2-control \
  ros-lyrical-joint-state-publisher \
  ros-lyrical-moveit \
  ros-lyrical-navigation2 \
  ros-lyrical-nav2-bringup \
  ros-lyrical-pinocchio \
  ros-lyrical-ros2-control \
  ros-lyrical-ros2-controllers \
  ros-lyrical-slam-toolbox \
  ros-lyrical-topic-tools \
  && apt-get clean && rm -rf /var/lib/apt/lists/*

################################################################################

# Tell colcon how to build the packages of Toyota for ROS 2 Jazzy on Lyrical, in every workspace of the container.

COPY <<'EOF' /opt/openrosde/hsr/ament-target-dependencies.cmake
# Give back 'ament_target_dependencies' of 'ament_cmake', which ROS 2 Lyrical removed and which the packages of Toyota for ROS 2 Jazzy call.
# CMake includes this file at the 'project' command of every package, as 'CMAKE_PROJECT_INCLUDE' of '/opt/openrosde/hsr/colcon-defaults.yaml' says.
if(NOT COMMAND ament_target_dependencies)
  function(ament_target_dependencies TARGET_NAME)
    set(LINK_SCOPE "")
    foreach(ARGUMENT ${ARGN})
      if(ARGUMENT MATCHES "^(PUBLIC|PRIVATE|INTERFACE)$")
        set(LINK_SCOPE ${ARGUMENT})
      elseif(NOT ARGUMENT STREQUAL "SYSTEM")
        if(NOT ${ARGUMENT}_FOUND)
          message(FATAL_ERROR "The package '${ARGUMENT}' was not found before 'ament_target_dependencies'.")
        endif()
        if(${ARGUMENT}_TARGETS)
          target_link_libraries(${TARGET_NAME} ${LINK_SCOPE} ${${ARGUMENT}_TARGETS})
        else()
          if(LINK_SCOPE)
            target_include_directories(${TARGET_NAME} ${LINK_SCOPE} ${${ARGUMENT}_INCLUDE_DIRS})
          else()
            target_include_directories(${TARGET_NAME} PUBLIC ${${ARGUMENT}_INCLUDE_DIRS})
          endif()
          target_link_libraries(${TARGET_NAME} ${LINK_SCOPE} ${${ARGUMENT}_LIBRARIES})
        endif()
      endif()
    endforeach()
  endfunction()
endif()
EOF

# Skip the tests of the packages, some of which need packages that are not released for Lyrical, and the packages that the simulation, MoveIt, and Nav2 do not use, such as the drivers and the localizers.
COPY <<'EOF' /opt/openrosde/hsr/colcon-defaults.yaml
build:
  cmake-args:
    - -DBUILD_TESTING=OFF
    - -DCMAKE_PROJECT_INCLUDE=/opt/openrosde/hsr/ament-target-dependencies.cmake
  packages-ignore:
    - hsrb_diagnostic_broadcaster
    - hsrb_gripper_fake_interface
    - hsrb_ik_solver_node
    - hsrb_manipulation_launch
    - hsrb_planner_plugins
    - hsrb_rosnav
    - hsrb_timeopt_ros
    - tmc_astar_lib
    - tmc_base_path_follower
    - tmc_base_path_planner
    - tmc_base_velocity_adjuster
    - tmc_camera_diag_updater
    - tmc_collision_detector
    - tmc_computer_monitor
    - tmc_diag_updater_common
    - tmc_eigen_bridge
    - tmc_eigen_utils
    - tmc_grid_map_server
    - tmc_hardware_interface
    - tmc_imu_diag_updater
    - tmc_imu_wheel_odometry
    - tmc_laser_2d_localizer
    - tmc_manipulation_base
    - tmc_manipulation_msgs
    - tmc_manipulation_types_bridge
    - tmc_manipulation_util
    - tmc_map_merger
    - tmc_marker_based_localizer
    - tmc_move_base
    - tmc_msgs
    - tmc_pgr_camera
    - tmc_planning_msgs
    - tmc_point_cloud_accumulator
    - tmc_pose_2d_lib
    - tmc_pose_integrator
    - tmc_robot_collision_detector
    - tmc_safety_velocity_limiter
    - tmc_sanyo_battery
    - tmc_stl_loader
    - tmc_utils_py
    - tmc_velocity_acceleration_limiter
    - tmc_velocity_switcher
    - tmc_viewpoint_controller
    - tmc_vision_msgs
EOF
ENV COLCON_DEFAULTS_FILE=/opt/openrosde/hsr/colcon-defaults.yaml

################################################################################

# Set the platform identifier as an environment variable.
ARG OPENROSDE_ROBOT_PLATFORM=hsr-ros2
ENV OPENROSDE_ROBOT_PLATFORM=${OPENROSDE_ROBOT_PLATFORM}

# Pass variables for version traceability.
ARG OPENROSDE_DOCKERFILE_COMMIT_SHORT_SHA
ENV OPENROSDE_DOCKER_IMAGE_VERSION=${OPENROSDE_DOCKERFILE_COMMIT_SHORT_SHA}
