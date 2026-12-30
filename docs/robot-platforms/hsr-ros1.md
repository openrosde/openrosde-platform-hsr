# HSR

Platform-specific documentation for the [Toyota HSR (Human Support Robot)](https://www.toyota-global.com/innovation/partner_robot/family_2.html) within OpenRoSDE.

## 🔗 External Resources

- HSR project on GitHub: [https://github.com/hsr-project](https://github.com/hsr-project)
- WRS Docker reference: [https://github.com/hsr-project/tmc_wrs_docker](https://github.com/hsr-project/tmc_wrs_docker)
- Binary Docker image: [`ghcr.io/hsr-project/tmc_wrs_binary:noetic-latest`](https://github.com/hsr-project/tmc_wrs_docker/pkgs/container/tmc_wrs_binary)

## ⚠️ Hybrid Distribution Model

The HSR platform image in OpenRoSDE is built as a **multi-stage Docker image** that combines a public image of Toyota Motor Corporation with the base image of OpenRoSDE:

- **Stage 1 (`hsr_binary`):** `ghcr.io/hsr-project/tmc_wrs_binary:noetic-latest`, the WRS competition binary image that ships the full HSR ROS Noetic stack (URDF, SRDF, MoveIt configuration, navigation stack, controllers, all `tmc_*` and `hsrb_*` packages, and the WRS competition worlds).
- **Stage 2 (main):** the OpenRoSDE base image (`openrosde-base-ros1`), which provides CUDA, ROS Noetic desktop-full, FlexBE, `wmctrl`, and the OpenRoSDE helper scripts.

The build merges the additional `/opt/ros/noetic/` entries (HSR-specific packages built with `--cmake-args -DCMAKE_INSTALL_PREFIX=/opt/ros/noetic`) from the binary image into the OpenRoSDE base without clobbering any existing files.
Sourcing `/opt/ros/noetic/setup.bash` is sufficient, and no separate workspace overlay is needed.

This approach was chosen because:

- Toyota develops the sources of the HSR stack on ROS 2, which the platform `hsr-ros2` builds, as [hsr-ros2.md](hsr-ros2.md) describes.
- The binary image holds the simulation of the HSR on ROS Noetic already built, from the public submodules of [https://github.com/hsr-project/tmc_wrs_binary](https://github.com/hsr-project/tmc_wrs_binary).
- The driver of the real robot is not part of it, and stays on the private `git.hsr.io` GitLab.

## 🔩 Hardware Overview

The Toyota HSR platform consists of the following components:

- **Robot:** [Toyota HSR (Human Support Robot)](https://www.toyota-global.com/innovation/partner_robot/family_2.html) mobile manipulator.
- **On-board computer:** Intel-based computer running Ubuntu with ROS.
- **Arm:** 5-DOF arm with parallel-jaw gripper and suction.
- **Base:** Omnidirectional base with two laser range finders.
- **Camera:** Head-mounted RGB-D camera.

## ⚙️ Platform Configuration

Clone this platform into `extensions/` of the core of OpenRoSDE, then switch to the Toyota HSR platform:

```shell
git clone https://github.com/openrosde/openrosde-platform-hsr.git extensions/openrosde-platform-hsr
bash ./SWITCH-ROBOT-PLATFORM.bash hsr-ros1
```

> [!NOTE]
> The switch creates the `.env.custom` file of the core with the Toyota HSR configuration of `env/hsr-ros1.env`, then clones the Git submodules of every extension and applies their patches.

> [!IMPORTANT]
> The first build of `hsr-ros1-devel` downloads `ghcr.io/hsr-project/tmc_wrs_binary:noetic-latest` (several GB).
> Ensure a stable, high-speed internet connection.

## 🌐 Network Configuration

The Toyota HSR robot uses mDNS host names for network discovery.

| Device | Host Name | Notes |
| --- | --- | --- |
| Toyota HSR | `hsrb.local` | Default mDNS hostname |

To connect to the real robot, update the ROS master hostname in `.env.custom`:

```shell
OPENROSDE_ROS_REMOTE_HOSTNAME=hsrb.local
```

## 🚀 Gazebo Simulation

Start the Toyota HSR Gazebo simulation using the `tmux` session of the platform:

```shell
bash ./RUN-TMUX-SESSION.bash "${USER}" default-gazebo
```

Or start the launch files manually in the Docker container:

```shell
roslaunch openrosde_hsr_launch hsr_bringup_default_gazebo.launch
roslaunch openrosde_hsr_launch hsr_rviz_default.launch
```

> [!NOTE]
> `hsr_bringup_default_gazebo.launch` spawns the HSR-B in the WRS apartment world with all controllers loaded.
> Start MoveIt and the navigation stack separately with `hsr_moveit_default.launch` and `hsr_navigation_default_gazebo.launch`, which the `tmux` session starts in panes of their own.
> Click **2D Nav Goal** in RViz to send autonomous navigation goals.

## 🕐 Clock Synchronization

Clock synchronization is not configured for the Toyota HSR.

## 🤖 Real Robot Operation

> [!CAUTION]
> MoveIt moves the robot that it finds, so keep a person by the emergency stop.

Real robot bringup is not configured: Toyota's `tmc_wrs_binary` image only ships the simulation stack.
The real HSR driver is hosted on the private `git.hsr.io` GitLab and requires a Toyota HSR Community account.
The layout `default-realworld` therefore opens RViz and MoveIt alone, for an HSR that something else has brought up, and it connects to the real robot.

## 📋 Launch Files Reference

The following launch files are available for the Toyota HSR platform (package: `openrosde_hsr_launch`):

| Launch File | Description |
| --- | --- |
| `hsr_bringup_default_gazebo.launch` | Spawns the HSR in the WRS 2020 Gazebo world with open-source controllers. |
| `hsr_rviz_default.launch` | RViz with the OpenRoSDE-owned `config/rviz/hsr_rviz_default.rviz` layout. |
| `hsr_moveit_default.launch` | MoveIt `move_group` for arm motion planning. |
| `hsr_navigation_default_gazebo.launch` | Navigation stack (AMCL + `move_base`) with the WRS 2020 pre-built map. |

## 🧪 FlexBE Behavior

The `openrosde_hsr_flexbe_behaviors` package provides an example behavior that loops navigation between two waypoints in the WRS 2020 apartment world using `MoveBaseState` and `WaitState`.

To start the FlexBE behavior engine and app:

```shell
roslaunch openrosde_launch flexbe_app_default.launch
```

Load the `HSR Example Behavior` behavior in the FlexBE App and press **Start**.

> [!WARNING]
> The behavior drives the robot as soon as it starts, to fixed positions of the simulated apartment, so never start it with another map, and start it on the real robot only with a person beside it.

## 📜 Third-Party Software and Licensing

This platform is distributed under the [Apache License 2.0](../../LICENSE).
The HSR platform image bundles third-party software whose licenses apply to the resulting Docker image:

| Component | Source | License |
| --- | --- | --- |
| `tmc_wrs_binary` (HSR ROS Noetic stack: URDF, SRDF, MoveIt, navigation, controllers, all `hsrb_*` and `tmc_*` packages, WRS apartment world) | `ghcr.io/hsr-project/tmc_wrs_binary:noetic-latest`, made from [https://github.com/hsr-project/tmc_wrs_binary](https://github.com/hsr-project/tmc_wrs_binary) | [BSD 3-Clause Clear](https://spdx.org/licenses/BSD-3-Clause-Clear.html) (Toyota Motor Corporation), apart from the parts below |
| `hsrb_meshes` (meshes of the HSR, inside `tmc_wrs_binary`) | [https://github.com/hsr-project/hsrb_meshes](https://github.com/hsr-project/hsrb_meshes) | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Toyota Motor Corporation) |
| `tmc_wrs_gazebo_worlds` (object models of the WRS apartment world, inside `tmc_wrs_binary`) | [https://github.com/hsr-project/tmc_wrs_gazebo](https://github.com/hsr-project/tmc_wrs_gazebo) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) for `person_standing` |
| `hsrb_gazebo_plugins`, its folder `thirdparty` (plugins of Gazebo, inside `tmc_wrs_binary`) | [https://github.com/hsr-project/hsrb_gazebo_plugins](https://github.com/hsr-project/hsrb_gazebo_plugins) | Apache-2.0 (Open Source Robotics Foundation) |
| `bio_ik`, `iris_lama`, `iris_lama_ros`, `offset_diff_drive_controller`, and the packages of `mobile-manipulator-tools` (inside `tmc_wrs_binary`) | Submodules of [https://github.com/hsr-project/tmc_wrs_binary](https://github.com/hsr-project/tmc_wrs_binary) | BSD (their authors) |
| `tmc_wrs_docker` reference (build recipes and helpers) | [hsr-project/tmc_wrs_docker](https://github.com/hsr-project/tmc_wrs_docker) | [BSD 3-Clause Clear](https://spdx.org/licenses/BSD-3-Clause-Clear.html) (Toyota Motor Corporation) |
| `openrosde_hsr_launch`, `openrosde_hsr_behaviors` (this repository) | [https://github.com/openrosde/openrosde-platform-hsr](https://github.com/openrosde/openrosde-platform-hsr) | [Apache-2.0](../../LICENSE) (Coarobo GK) |

> [!IMPORTANT]
> The sources of the simulation are public, as the submodules of [https://github.com/hsr-project/tmc_wrs_binary](https://github.com/hsr-project/tmc_wrs_binary), and this repository holds no copy of them.
> The driver of the real robot is on the private [`git.hsr.io`](https://git.hsr.io/) GitLab, which requires a Toyota HSR Community account.

> [!WARNING]
> `hsrb_meshes` holds the meshes of the HSR under CC BY-NC-ND 4.0, which allows no commercial use, and no sharing of a modified version.
> The image `hsr-ros1-devel` redistributes them inside `tmc_wrs_binary`, so a commercial use of the image needs the agreement of the rights holder.

These licenses ask for their notices and their authors to be named wherever the image goes, so [`NOTICE`](../../NOTICE) of this repository does so for the published image `hsr-ros1-devel`.
