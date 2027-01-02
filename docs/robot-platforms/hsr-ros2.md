# HSR on ROS 2

Platform-specific documentation for the [Toyota HSR (Human Support Robot)](https://global.toyota/en/detail/8709541) on ROS 2 Lyrical Luth within OpenRoSDE, beside the platform `hsr-ros1` of the same robot on ROS 1 Noetic, which [hsr-ros1.md](hsr-ros1.md) describes.
The robot itself is the same on both, so that page describes its hardware once.

> [!WARNING]
> **On ROS 2, this platform is experimental: it has run in Gazebo only, and never on a real HSR, since its maintainers have no access to the robot.**

## 🔗 External Resources

- HSR project on GitHub, branches `jazzy`: [https://github.com/hsr-project](https://github.com/hsr-project)
- ROS 2 in OpenRoSDE: [https://github.com/openrosde/openrosde/blob/dev/docs/ros2.md](https://github.com/openrosde/openrosde/blob/dev/docs/ros2.md)

## ⚙️ Platform Configuration

Clone this platform into `extensions/` of the core of OpenRoSDE, then switch to the platform on ROS 2:

```shell
git clone https://github.com/openrosde/openrosde-platform-hsr.git extensions/openrosde-platform-hsr
bash ./SWITCH-ROBOT-PLATFORM.bash hsr-ros2
```

| Item      | Value                                                                                                     |
| --------- | --------------------------------------------------------------------------------------------------------- |
| Image     | `hsr-ros2-devel`, built from `docker/hsr-ros2-devel/Dockerfile` on `openrosde-base-ros2`                  |
| Workspace | `ros2/hsr_colcon_ws/`, with `openrosde_hsr_launch`, `openrosde_hsr_behaviors`, and the packages of Toyota |
| Panes     | `tmux/hsr-ros2.panes`, in the layouts `default-gazebo` and `default-realworld`                            |
| Domain    | `OPENROSDE_ROS2_DOMAIN_ID=0`, which every machine of the session must share                               |

Toyota publishes the packages of the HSR for ROS 2 Jazzy as sources, so the workspace builds them from Git submodules, each pinned at one commit, and needs no binary image of Toyota as `hsr-ros1` does.
The patches of `patches/ros2/hsr_colcon_ws/src/` make them build and run on Lyrical.
Two of them correct a behavior instead: `0002-turn-base-faster.patch` of `hsrb_rosnav` lets the navigation turn the base at up to 1.5 rad/s, as on ROS 1, since the base stayed on the spot at 0.3 rad/s when its goal was behind it, and `0002-fix-odometry-spikes.patch` of `tmc_gazebo` removes single speeds of more than 100 rad/s from `/odom` of the simulation.
The image tells `colcon` through `/opt/openrosde/hsr/colcon-defaults.yaml` which packages to leave out, such as the drivers and the localizers, which the simulation does not use.
This list holds for every `colcon build` in the container, so a package of the user workspace with one of these names is left out too.

## 🔀 Name Changes

Both platforms start the same parts of the robot.
These names change on ROS 2, so an application that uses one of them needs the new one:

| Name                  | ROS 1                                                                                      | ROS 2                                                                    |
| --------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| Launch file of MoveIt | `hsr_moveit_default.launch`                                                                | `hsr_moveit_default.launch.xml environment:=<environment>`               |
| Launch file of RViz   | `hsr_rviz_default.launch`                                                                  | `hsr_rviz_default.launch.xml environment:=<environment>`                 |
| World of Gazebo       | World of the WRS 2020                                                                      | `apartment.world` of `tmc_gazebo_worlds`                                 |
| Velocity of the base  | `/hsrb/command_velocity`                                                                   | `/omni_base_controller/cmd_vel`, a `geometry_msgs/msg/Twist`             |
| Topics of the sensors | Under `/hsrb`, such as `/hsrb/base_scan` and `/hsrb/head_rgbd_sensor/rgb/image_rect_color` | Without it, such as `/scan` and `/head_rgbd_sensor/rgb/image_rect_color` |
| Odometry              | `/hsrb/odom`                                                                               | `/odom`                                                                  |
| Controllers           | Under `/hsrb`, such as `/hsrb/arm_trajectory_controller`                                   | At the root, such as `/arm_trajectory_controller`                        |
| Navigation goal       | Action `/move_base`                                                                        | Action `/navigate_to_pose`                                               |
| Robot description     | Parameter `/robot_description`                                                             | Topic `/robot_description`, a latched `std_msgs/msg/String`              |
| SRDF                  | Parameter `/robot_description_semantic`                                                    | Topic `/robot_description_semantic`, a latched `std_msgs/msg/String`     |
| Action of MoveIt      | `/move_group`                                                                              | `/move_group`, which upstream names `/move_action`                       |

> [!NOTE]
> The navigation of Toyota on ROS 2 never moves the base sideways and stops within 0.25 m and 0.25 rad of its goal, while the one on ROS 1 also moves it sideways and stops within 0.1 m and 0.1 rad.
> The base itself still takes a sideways velocity on `/omni_base_controller/cmd_vel`.

## 🎮 Gazebo Simulation

Open the `tmux` session of the simulation, whose panes start the bringup, RViz, the navigation, and MoveIt, each after a key press:

```shell
bash ./RUN-TMUX-SESSION.bash "${USER}" default-gazebo
```

The robot starts in the middle of the apartment, which is the origin of the map of `config/maps/gazebo/apartment/` in `openrosde_hsr_launch`.
Press `l` in each pane, which keeps the simulation on this machine, away from a real robot on the network.

Plan and execute a motion with the panel `MotionPlanning` of RViz, set the pose of the robot or a goal of the navigation with its tools `2D Pose Estimate` and `2D Goal Pose`, or send a goal to the action `/move_group` or `/navigate_to_pose`.
RViz draws in the frame `map` of the navigation, so it shows the robot once the navigation runs, or at once with `fixed_frame:=odom`.

To start another world of [tmc_gazebo_worlds](https://github.com/hsr-project/tmc_gazebo/tree/jazzy/tmc_gazebo_worlds/worlds), name it with the start position of the robot in it:

```shell
ros2 launch openrosde_hsr_launch hsr_bringup_default_gazebo.launch.xml gazebo_world:=$(ros2 pkg prefix --share tmc_gazebo_worlds)/worlds/empty.world x_pos:=0.0 y_pos:=0.0
```

The navigation loads the map of the apartment, so leave its pane closed in another world, or give it a map of that world with `map:=<path>`.

> [!NOTE]
> Keep the robot clear of the walls at the start, since the simulation of a robot inside a wall slows down to a few percent of the real time.

## 🤖 Real Robot

> [!CAUTION]
> Nobody has run this platform with a real HSR on ROS 2, since its maintainers have no access to the robot.
> MoveIt moves the arm and the base of the robot that it finds, so keep a person by the emergency stop.

The driver of the real robot is on the private [`git.hsr.io`](https://git.hsr.io/) GitLab, which requires a Toyota HSR Community account, so this platform has no bringup for it.
The layout `default-realworld` therefore opens RViz and MoveIt alone, for an HSR that something else has brought up.

1. Set `OPENROSDE_ROS_REMOTE_HOSTNAME` in `.env.custom` to the host name of the robot, and `OPENROSDE_ROS2_DOMAIN_ID` to the domain that its nodes run in.
2. Open the session of the real robot:

    ```shell
    bash ./RUN-TMUX-SESSION.bash "${USER}" default-realworld
    ```

3. Press `r` in the panes of RViz and MoveIt, which then look for the robot on the network.

## 📋 Launch Files Reference

The following launch files are available for the platform (package: `openrosde_hsr_launch`):

| Launch File                                | Description                                                                         |
| ------------------------------------------ | ----------------------------------------------------------------------------------- |
| `hsr_bringup_default_gazebo.launch.xml`    | Toyota HSR in the apartment world of Gazebo, with `gui:=false` for the server alone |
| `hsr_moveit_default.launch.xml`            | MoveIt motion planning, with `environment:=gazebo` or `environment:=realworld`      |
| `hsr_navigation_default_gazebo.launch.xml` | Nav2 and AMCL in the apartment world of Gazebo                                      |
| `hsr_rviz_default.launch.xml`              | RViz visualization, with `environment:=gazebo` or `environment:=realworld`          |

## 🧪 FlexBE Behavior

The `openrosde_hsr_flexbe_behaviors` package provides an example behavior that loops the navigation between two waypoints of the apartment world, using `NavigateToPoseState` of `openrosde_flexbe_states` of the core and `WaitState`.

To start the FlexBE behavior engine and WebUI:

```shell
ros2 launch openrosde_launch flexbe_webui_default.launch.xml
```

Start the bringup and the navigation, then load the `HSR Example Behavior` behavior in the WebUI and start it.

> [!WARNING]
> The behavior drives the base as soon as it starts, to positions of the apartment world alone, so never start it with a real robot, whose map is another one.

## 🧪 Continuous Integration

- The CI of the core builds `hsr-ros2-devel` on the base image of ROS 2 and tests the setup `hsr-ros2`: it builds the colcon workspace, checks the robot model through `rosbridge`, and resolves every launch entry point of the panes, with the files that it includes and the programs that it runs.
- `ci/check-in-container.bash` then runs `ci/check-ros2-robot.bash` in the container with no network, which starts `ci/hsr_ros2_check.launch.xml` with the robot in an empty world of Gazebo without a window.
- `ci/check-ros2-robot.py` checks the controllers and the sensors, plans and executes motions of the arm, and of the arm with the base, through `/move_group`, opens and closes the gripper, and drives the base in three directions.
- It then runs `ci/check-example-behavior.bash`, which drives the robot for one lap of the example behavior in Gazebo, with Nav2, and fails unless every motion brings it to its waypoint and a stop leaves it still.

## 📜 Third-Party Software and Licensing

This platform is distributed under the [Apache License 2.0](../../LICENSE), apart from the patches of `patches/ros2/`.
Its colcon workspace builds packages of Toyota Motor Corporation from Git submodules, and the image `hsr-ros2-devel` holds none of them:

| Component                                                                                                                                                                                                                | Source                                                                                                                      | License                                                                                                                                             |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `hsrb_common`, `hsrb_controllers`, `hsrb_manipulation`, `hsrb_rosnav`, `hsrb_simulator`, `tmc_common`, `tmc_common_msgs`, `tmc_drivers`, `tmc_gazebo`, `tmc_manipulation_base`, `tmc_navigation`, `tmc_realtime_control` | Git submodules from [https://github.com/hsr-project](https://github.com/hsr-project), branches `jazzy`                      | [BSD-3-Clause-Clear](https://spdx.org/licenses/BSD-3-Clause-Clear.html) (Toyota Motor Corporation)                                                  |
| `hsrb_moveit`                                                                                                                                                                                                            | Git submodule from [https://github.com/hsr-project/hsrb_moveit](https://github.com/hsr-project/hsrb_moveit), branch `jazzy` | [BSD-3-Clause-Clear](https://spdx.org/licenses/BSD-3-Clause-Clear.html) (Toyota Motor Corporation) in its `LICENSE.txt` and its packages, see below |
| The patches of `patches/ros2/hsr_colcon_ws/src/` (this repository)                                                                                                                                                       | [https://github.com/openrosde/openrosde-platform-hsr](https://github.com/openrosde/openrosde-platform-hsr)                  | [BSD-3-Clause-Clear](https://spdx.org/licenses/BSD-3-Clause-Clear.html), as modifications of the packages that they patch                           |

The meshes of the camera D435 in the package `hsrb_parts_description` of `hsrb_common` come from [https://github.com/IntelRealSense/realsense-ros](https://github.com/IntelRealSense/realsense-ros), under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0), as the `NOTICE` of that package says.

> [!WARNING]
> `hsrb_moveit` holds a second license file, `LICENCE.txt`, the "HSR Software License for Community Software A (Version 1.0)", which reserves the software for the members of the HSR Developers Community.
> Read both files before using it: [https://github.com/hsr-project/hsrb_moveit/tree/jazzy](https://github.com/hsr-project/hsrb_moveit/tree/jazzy).
> This repository only pins it as a Git submodule, holds no patch of it, and never redistributes it.
