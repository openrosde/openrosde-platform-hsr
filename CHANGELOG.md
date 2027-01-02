# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/2.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- The tests run the example behavior on ROS 1 and ROS 2 in Gazebo and check that the robot follows each move, and that it stops when the behavior stops (#10).
- The robot takes part in the benchmark of OpenRoSDE on ROS 1 and ROS 2, which gives every robot the same missions in simulation, and the CI runs each mission once (#10).

### Fixed

- On ROS 1, the example behavior sends its waypoints in the frame of the map, and no longer in that of the odometry, which drifts (#10).

## [4.0.0-beta.1] - 2026-12-31

Version 4 of the HSR adds its simulation on ROS 2 beside ROS 1.
It goes with the core 4.0 of OpenRoSDE.
It is a beta, since this version has never run on a real HSR, so keep a person beside the robot, with its emergency stop at hand, for its first motions.
On ROS 2 it is experimental, and has run in simulation only.

### Added

- The platform `hsr-ros2` runs the HSR on ROS 2 Lyrical in simulation, with Gazebo, MoveIt, Nav2, and a behavior of FlexBE, from the packages that Toyota publishes, and stays experimental, since no real robot has run it (#4).
- On ROS 2, the simulation runs without a screen, such as over SSH (#4).

### Changed

- **Breaking:** The platform on ROS 1 is now `hsr-ros1`, and its workspace moves from `ros/` to `ros1/` (#4).
  Migration: update the core and this repository together, then run `bash ./SWITCH-ROBOT-PLATFORM.bash hsr-ros1`, while the core still accepts the old name `hsr` with a warning.
- The image of ROS 1 pins the packages of Toyota by their digest (#4).
- Every command that moves the real robot has a warning beside it, and `README.md` says what has run on real hardware so far (#4).

### Removed

- **Breaking:** The Terminator layouts are gone, since `RUN-TMUX-SESSION.bash` opens the same terminals (#4).

### Fixed

- On ROS 1, the simulation publishes the odometry of the robot (#4).
- The bringup of the real robot ends with an error, since this platform has none, where it ended with success (#4).

## [3.1.0] - 2026-12-31

The first version of the HSR in its own repository.
It goes with the core 3.1 of OpenRoSDE.

### Added

- The platform `hsr` runs the Toyota HSR in simulation on ROS 1 Noetic, with MoveIt, navigation, and Gazebo.

[Unreleased]: https://github.com/openrosde/openrosde-platform-hsr/compare/v4.0.0-beta.1...dev
[4.0.0-beta.1]: https://github.com/openrosde/openrosde-platform-hsr/compare/v3.1.0...v4.0.0-beta.1
[3.1.0]: https://github.com/openrosde/openrosde-platform-hsr/releases/tag/v3.1.0
