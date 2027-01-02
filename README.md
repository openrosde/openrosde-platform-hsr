<p align="center">
  <a href="https://openrosde.org/">
    <img src="https://raw.githubusercontent.com/openrosde/.github/main/profile/assets/robots/hsr.svg" alt="Silhouette of the HSR" width="192" height="192">
  </a>
</p>

# OpenRoSDE Platform HSR

The Toyota HSR (Human Support Robot) platforms of [OpenRoSDE](https://github.com/openrosde/openrosde), read "Open Robotic SDE", the open-source Software Development Environment for collaborative robotics research maintained by [Coarobo GK](https://coarobo.com/): `hsr-ros1` on ROS 1 Noetic, and `hsr-ros2` on ROS 2 Lyrical beside it, in simulation.
It is an extension that OpenRoSDE finds by name once it is cloned into `extensions/openrosde-platform-hsr/` of the core.

[![Test with OpenRoSDE](https://github.com/openrosde/openrosde-platform-hsr/actions/workflows/test-with-openrosde.yml/badge.svg?branch=main)](https://github.com/openrosde/openrosde-platform-hsr/actions/workflows/test-with-openrosde.yml)
[![ROS Noetic](https://img.shields.io/badge/ROS_Noetic-Framework-blue?logo=ros&logoColor=white)](http://wiki.ros.org/noetic)
[![ROS 2 Lyrical](https://img.shields.io/badge/ROS_2_Lyrical-Framework-blue?logo=ros&logoColor=white)](https://docs.ros.org/en/lyrical/)
[![Gazebo](https://img.shields.io/badge/Gazebo-Simulator-blue)](http://gazebosim.org/)
[![OpenRoSDE](https://img.shields.io/badge/OpenRoSDE-Platform-blue)](https://github.com/openrosde/openrosde)

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-green)](LICENSE)

## 🤖 Robot Platform

| Platform   | Robot                                                                       | ROS           | Documentation                                                        |
| ---------- | --------------------------------------------------------------------------- | ------------- | -------------------------------------------------------------------- |
| `hsr-ros1` | [Toyota HSR (Human Support Robot)](https://github.com/hsr-project)          | ROS 1 Noetic  | [docs/robot-platforms/hsr-ros1.md](docs/robot-platforms/hsr-ros1.md) |
| `hsr-ros2` | [Toyota HSR (Human Support Robot)](https://github.com/hsr-project) on ROS 2 | ROS 2 Lyrical | [docs/robot-platforms/hsr-ros2.md](docs/robot-platforms/hsr-ros2.md) |

> [!WARNING]
> **On ROS 2, this platform is experimental: it has run in Gazebo only, and never on a real HSR, since its maintainers have no access to the robot.**
> The current version for ROS 1 has not run on a real HSR either, so keep a person beside the robot, with its emergency stop at hand, for its first motions with it.

## 🚀 Quick Start

1. Clone and set up the core of OpenRoSDE on the Ubuntu development machine, as its [Quick Start](https://github.com/openrosde/openrosde#-quick-start) describes:

    ```shell
    git clone https://github.com/openrosde/openrosde.git && cd openrosde/
    bash ./SETUP-DEVEL-MACHINE.bash
    ```

    Reboot the machine, or log out and in again, so that your account may use Docker, then go back into `openrosde/`.

2. Clone this platform into `extensions/` of the core:

    ```shell
    git clone https://github.com/openrosde/openrosde-platform-hsr.git extensions/openrosde-platform-hsr
    ```

3. Switch to the platform, `hsr-ros1` on ROS 1 or `hsr-ros2` on ROS 2, which also clones the Git submodules of every extension and applies their patches:

    ```shell
    bash ./SWITCH-ROBOT-PLATFORM.bash hsr-ros1
    ```

4. Pull or build the Docker images, then run the container:

    ```shell
    bash ./BUILD-DOCKER-IMAGE.bash
    bash ./RUN-DOCKER-CONTAINER.bash
    ```

5. Inside the container, build the Catkin workspaces, or the colcon workspaces on ROS 2:

    ```shell
    openrosde-initialize-new-container
    ```

6. Exit the container (`Ctrl+d`) and open the `tmux` session of the platform:

    ```shell
    bash ./RUN-TMUX-SESSION.bash
    ```

The core needs no change to find the platform, since `bash ./SWITCH-ROBOT-PLATFORM.bash` lists every platform of the cloned extensions.
Update the platform with `git -C extensions/openrosde-platform-hsr pull`, then `bash ./scripts/update-git-submodules.bash`.

## 📁 Directory Structure

| Path                                        | Content                                                                                                                                                                                                                                                                                                                    |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `env/hsr-ros1.env`                          | Default setup of the platform, which `bash ./SWITCH-ROBOT-PLATFORM.bash hsr-ros1` copies to `.env.custom` of the core.                                                                                                                                                                                                     |
| `docker/hsr-ros1-devel/Dockerfile`          | Platform image `hsr-ros1-devel`, built on the image `openrosde-base-ros1` of the core.                                                                                                                                                                                                                                     |
| `docker/docker-compose-hsr-ros1.yaml`       | Docker Compose overlay of the platform.                                                                                                                                                                                                                                                                                    |
| `ros1/hsr_catkin_ws/`                       | Catkin workspace with `openrosde_hsr_launch` and `openrosde_hsr_behaviors`.                                                                                                                                                                                                                                                |
| `tmux/hsr-ros1.panes`                       | Panes of the `tmux` sessions of the platform.                                                                                                                                                                                                                                                                              |
| `scripts/hsr-ros1/`                         | Script that `BRINGUP-ROS-ROBOT.bash` of the core calls, which explains that the real HSR cannot be brought up from OpenRoSDE.                                                                                                                                                                                              |
| `docs/robot-platforms/hsr-ros1.md`          | Documentation of the platform.                                                                                                                                                                                                                                                                                             |
| `env/hsr-ros2.env`                          | Default setup of the platform on ROS 2, which sets `OPENROSDE_ROS_VERSION=2` and `OPENROSDE_ROS_DISTRO=lyrical`.                                                                                                                                                                                                           |
| `docker/hsr-ros2-devel/Dockerfile`          | Platform image `hsr-ros2-devel`, built on the image `openrosde-base-ros2` of the core.                                                                                                                                                                                                                                     |
| `docker/docker-compose-hsr-ros2.yaml`       | Docker Compose overlay of the platform on ROS 2.                                                                                                                                                                                                                                                                           |
| `ros2/hsr_colcon_ws/`                       | Colcon workspace with `openrosde_hsr_launch`, `openrosde_hsr_behaviors`, and the thirteen Git submodules `hsrb_*` and `tmc_*` of Toyota.                                                                                                                                                                                   |
| `patches/ros2/hsr_colcon_ws/src/`           | Patches that build seven of the submodules on ROS 2 Lyrical and run them in its Gazebo and its Nav2, licensed under BSD-3-Clause-Clear as modifications of their files.                                                                                                                                                    |
| `tmux/hsr-ros2.panes`                       | Panes of the `tmux` sessions of the platform on ROS 2.                                                                                                                                                                                                                                                                     |
| `ci/check-in-container.bash`                | Check of the sensors, the arm, the gripper, and the base in Gazebo, which the CI runs with no network through `ci/check-ros2-robot.bash`, `ci/check-ros2-robot.py`, and `ci/hsr_ros2_check.launch.xml`, and of the example behavior with its navigation on both versions of ROS, through `ci/check-example-behavior.bash`. |
| `ci/allowed-simulation-launches.txt`        | Launch file of the simulation that the check may start, which the CI of the core reads.                                                                                                                                                                                                                                    |
| `benchmark/`                                | Settings of the robot for the [benchmark](https://github.com/openrosde/openrosde/blob/dev/docs/benchmark.md) of OpenRoSDE, whose simulation `ci/start-simulation.bash` starts.                                                                                                                                             |
| `docs/robot-platforms/hsr-ros2.md`          | Documentation of the platform on ROS 2.                                                                                                                                                                                                                                                                                    |
| `.github/workflows/test-with-openrosde.yml` | Workflow that tests this platform with the core of OpenRoSDE, as [Continuous Integration](#-continuous-integration) describes.                                                                                                                                                                                             |
| `.gitmodules`                               | Git submodules of the colcon workspace, which `bash ./scripts/update-git-submodules.bash` of the core clones.                                                                                                                                                                                                              |
| `LICENSE`                                   | Text of the Apache License 2.0.                                                                                                                                                                                                                                                                                            |
| `NOTICE`                                    | MIT notice of the earlier code and notices of third-party software.                                                                                                                                                                                                                                                        |

The layout is the one of the core, which the [Extensions](https://github.com/openrosde/openrosde/blob/dev/docs/extensions.md) guide of OpenRoSDE describes.

## 📖 Documentation

| Document                                                                                       | Description                                                                                 |
| ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| [Robot Platforms / HSR](docs/robot-platforms/hsr-ros1.md)                                      | Toyota HSR (Human Support Robot) configuration, simulation, and operation                   |
| [Robot Platforms / HSR on ROS 2](docs/robot-platforms/hsr-ros2.md)                             | Toyota HSR (Human Support Robot) on ROS 2 Lyrical: packages, simulation, real robot, and CI |
| [`openrosde_hsr_launch`](ros1/hsr_catkin_ws/src/openrosde_hsr_launch/README.md)                | Launch files of the platform on ROS 1                                                       |
| [`openrosde_hsr_behaviors`](ros1/hsr_catkin_ws/src/openrosde_hsr_behaviors/README.md)          | FlexBE behaviors of the platform on ROS 1                                                   |
| [`openrosde_hsr_launch` on ROS 2](ros2/hsr_colcon_ws/src/openrosde_hsr_launch/README.md)       | Launch files of the platform on ROS 2                                                       |
| [`openrosde_hsr_behaviors` on ROS 2](ros2/hsr_colcon_ws/src/openrosde_hsr_behaviors/README.md) | FlexBE behaviors of the platform on ROS 2                                                   |
| [ROS 2](https://github.com/openrosde/openrosde/blob/dev/docs/ros2.md)                          | How OpenRoSDE runs a platform on ROS 2 beside those on ROS 1                                |
| [Basic Usage](https://github.com/openrosde/openrosde/blob/dev/docs/basic-usage.md)             | Full setup guide of the core of OpenRoSDE                                                   |
| [Extensions](https://github.com/openrosde/openrosde/blob/dev/docs/extensions.md)               | How OpenRoSDE finds the files of a cloned extension and tests it                            |

## 🧪 Continuous Integration

`.github/workflows/test-with-openrosde.yml` runs on every push to `dev` or `main`, on every pull request, and by hand (`workflow_dispatch`).
It calls the reusable workflow `extension.yml` of the core, `openrosde/openrosde/.github/workflows/extension.yml@dev` with `core-ref: dev`, which publishes nothing:

- It checks out the core on `dev` and clones the public extensions that `ci/extensions.repos` of the core pins.
- It checks out the commit under test in place of the pinned clone of this platform, so that a pull request from a fork is tested too.
- It tests only the setups that activate this platform, `hsr-ros1` and `hsr-ros2`, and builds the image of each platform locally on the published images of the core.
- It builds the Catkin or colcon workspaces in that image, then checks every launch entry point of the panes and runs `ci/check-in-container.bash` of this platform in a container with no network.
- It also checks that no script of the CI can move a robot, and that the meshes of the workspaces convert into valid GLB files.

The CI of the core of OpenRoSDE tests this platform at the commit that `ci/extensions.repos` of the core pins: it builds or reuses the image `ghcr.io/openrosde/hsr-ros1-devel`, builds the Catkin workspaces in it, and checks every launch entry point of the panes.
It publishes the image as `dev` or `main` from those branches of the core, and under the tag of each release of the core.
It does the same for `hsr-ros2` with the image `hsr-ros2-devel` on the base image of ROS 2, builds its colcon workspace, and runs `ci/check-in-container.bash`, which moves the arm, the gripper, and the base in Gazebo, with no network.

## 🔗 External Resources

- OpenRoSDE: [https://github.com/openrosde/openrosde](https://github.com/openrosde/openrosde)
- OpenRoSDE website: [https://openrosde.org/](https://openrosde.org/)
- Coarobo GK: [https://coarobo.com/](https://coarobo.com/)
- Toyota HSR (Human Support Robot): [https://github.com/hsr-project](https://github.com/hsr-project)

## 🐛 Reporting Issues

Please report any issue of this platform using the GitHub issue tracker: [https://github.com/openrosde/openrosde-platform-hsr/issues](https://github.com/openrosde/openrosde-platform-hsr/issues).
Report any issue of the scripts, the images, or the CI of OpenRoSDE in the issue tracker of the core: [https://github.com/openrosde/openrosde/issues](https://github.com/openrosde/openrosde/issues).

## 🤝 Contributing

- This repository uses explicit commit messages following the [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) specification.
- Open pull requests into `dev`, where the workflow of [Continuous Integration](#-continuous-integration) tests them with the core.
- [`AGENTS.md`](AGENTS.md) holds the rules of this repository, for people and AI agents alike.
- This repository follows the conventions of the core, which [https://github.com/openrosde/openrosde/blob/dev/AGENTS.md](https://github.com/openrosde/openrosde/blob/dev/AGENTS.md) and [https://github.com/openrosde/openrosde/blob/dev/CONTRIBUTING.md](https://github.com/openrosde/openrosde/blob/dev/CONTRIBUTING.md) describe.
- The contributing guide of the organization applies to this repository, which has none of its own: [https://github.com/openrosde/.github/blob/main/CONTRIBUTING.md](https://github.com/openrosde/.github/blob/main/CONTRIBUTING.md).
- Report a security vulnerability privately, as the security policy of the organization describes: [https://github.com/openrosde/.github/blob/main/SECURITY.md](https://github.com/openrosde/.github/blob/main/SECURITY.md).

## 👥 Authors & Acknowledgment

OpenRoSDE is maintained by [Coarobo GK](https://coarobo.com/).
Its maintainers, authors, and contributors are listed in the README of the core: [https://github.com/openrosde/openrosde#-authors--acknowledgment](https://github.com/openrosde/openrosde#-authors--acknowledgment).

## 🕰️ History

The files of this platform come from the SDE, the predecessor of OpenRoSDE archived at [https://gitlab.com/coarobo/SDE](https://gitlab.com/coarobo/SDE), at commit [`041d164`](https://gitlab.com/coarobo/SDE/-/commit/041d164201db41ac35db5efd7889e6424a84deca) of `dev`, where their earlier history lives.

## ⚖️ License

```
Copyright 2019 Coarobo GK

Licensed under the Apache License, Version 2.0
```

See [`LICENSE`](LICENSE) for the license, and [`NOTICE`](NOTICE) for the MIT notice of the earlier code and the notices of third-party software.

## 📜 Third-Party Software

This repository holds no third-party code apart from the Git submodules that it pins, which it does not redistribute, and the patches that it applies to them.
The images `hsr-ros1-devel` and `hsr-ros2-devel` and the workspaces bring the third-party software below, each under its own license, as [`NOTICE`](NOTICE) records.

| Component                                                                                                                                                                    | Source                                                                                                                                                 | License                                                                                                                                        |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `tmc_wrs_binary`: the HSR stack of ROS Noetic with its URDF, SRDF, MoveIt configuration, navigation, controllers, `hsrb_*` and `tmc_*` packages, and the WRS apartment world | First stage of the image `hsr-ros1-devel`, `ghcr.io/hsr-project/tmc_wrs_binary:noetic-latest`, made from https://github.com/hsr-project/tmc_wrs_binary | [BSD-3-Clause-Clear](https://spdx.org/licenses/BSD-3-Clause-Clear.html) (TOYOTA MOTOR CORPORATION), apart from the rows below                  |
| `hsrb_meshes`: the meshes of the HSR                                                                                                                                         | Inside `tmc_wrs_binary`, from https://github.com/hsr-project/hsrb_meshes                                                                               | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (TOYOTA MOTOR CORPORATION)                                               |
| `tmc_wrs_gazebo_worlds`: the object models of the WRS apartment world, such as those of the YCB set                                                                          | Inside `tmc_wrs_binary`, from https://github.com/hsr-project/tmc_wrs_gazebo                                                                            | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) for `person_standing` |
| `hsrb_gazebo_plugins`: its plugins of Gazebo in `thirdparty`                                                                                                                 | Inside `tmc_wrs_binary`, from https://github.com/hsr-project/hsrb_gazebo_plugins                                                                       | Apache-2.0 (Open Source Robotics Foundation)                                                                                                   |
| `bio_ik`, `iris_lama`, `iris_lama_ros`, `offset_diff_drive_controller`, and the packages of `mobile-manipulator-tools`                                                       | Inside `tmc_wrs_binary`, from the submodules of https://github.com/hsr-project/tmc_wrs_binary                                                          | BSD (their authors)                                                                                                                            |
| ROS Noetic, Gazebo, FlexBE, and the other packages of the image `openrosde-base-ros1`                                                                                        | The core of OpenRoSDE, https://github.com/openrosde/openrosde                                                                                          | Per upstream, such as BSD, Apache-2.0, or MIT                                                                                                  |
| `hsrb_*` and `tmc_*` of Toyota on ROS 2                                                                                                                                      | Thirteen Git submodules of `ros2/hsr_colcon_ws/src/`, from https://github.com/hsr-project, branches `jazzy`                                            | [BSD-3-Clause-Clear](https://spdx.org/licenses/BSD-3-Clause-Clear.html) (TOYOTA MOTOR CORPORATION), see the note on `hsrb_moveit` below        |
| The patches of `patches/ros2/hsr_colcon_ws/src/`                                                                                                                             | This repository, as modifications of files of seven of these submodules                                                                                | [BSD-3-Clause-Clear](https://spdx.org/licenses/BSD-3-Clause-Clear.html)                                                                        |
| ROS 2 Lyrical, Gazebo Jetty, and the other packages of the image `openrosde-base-ros2`                                                                                       | The core of OpenRoSDE, https://github.com/openrosde/openrosde                                                                                          | Per upstream, such as BSD, Apache-2.0, or MIT                                                                                                  |

> [!WARNING]
> The meshes of the HSR in `hsrb_meshes` are licensed under CC BY-NC-ND 4.0, which allows no commercial use, and no sharing of a modified version.
> The image `hsr-ros1-devel` redistributes them inside `tmc_wrs_binary`, so a commercial use of the image needs the agreement of the rights holder.

> [!IMPORTANT]
> The image `hsr-ros1-devel` redistributes the binaries of `tmc_wrs_binary`, whose licenses ask for their notices and their authors to be named, as `NOTICE` does.
> Keep `NOTICE` with any copy of the image.

> [!WARNING]
> The submodule `hsrb_moveit` holds two license files, `LICENSE.txt` under the Clear BSD License, which its packages declare too, and an older `LICENCE.txt`, the "HSR Software License for Community Software A (Version 1.0)", which reserves the software for the members of the HSR Developers Community.
> This repository only pins it as a Git submodule, holds no patch of it, and never redistributes it, so read both files before using it: https://github.com/hsr-project/hsrb_moveit/tree/jazzy.
