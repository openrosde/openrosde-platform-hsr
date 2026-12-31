# openrosde_hsr_launch

The `openrosde_hsr_launch` package provides the launch files of the Toyota HSR platform on ROS 2, `hsr-ros2`, beside the package of the same name in `ros1/hsr_catkin_ws/` for the platform on ROS 1.

- Maintainer: Lotfi El Hafi ([lotfi@coarobo.com](mailto:lotfi@coarobo.com)).
- Author: Lotfi El Hafi ([lotfi@coarobo.com](mailto:lotfi@coarobo.com)).

## Gazebo Simulation

Recommended startup order:

```shell
ros2 launch openrosde_hsr_launch hsr_bringup_default_gazebo.launch.xml
ros2 launch openrosde_hsr_launch hsr_rviz_default.launch.xml environment:=gazebo
ros2 launch openrosde_hsr_launch hsr_moveit_default.launch.xml environment:=gazebo
ros2 launch openrosde_hsr_launch hsr_navigation_default_gazebo.launch.xml
```

To start the same Gazebo stack in the `tmux` session of the platform:

```shell
bash ./RUN-TMUX-SESSION.bash "${USER}" default-gazebo
```

## Real Robot

The launch files have never run with a real HSR, and none of them brings one up, as the [guide of the platform](../../../../docs/robot-platforms/hsr-ros2.md#-real-robot) says.

## Launch Files

| Launch File                                | Description                                                                         |
| ------------------------------------------ | ----------------------------------------------------------------------------------- |
| `hsr_bringup_default_gazebo.launch.xml`    | Toyota HSR in the apartment world of Gazebo, with `gui:=false` for the server alone |
| `hsr_moveit_default.launch.xml`            | MoveIt motion planning, with `environment:=gazebo` or `environment:=realworld`      |
| `hsr_navigation_default_gazebo.launch.xml` | Nav2 and AMCL in the apartment world of Gazebo                                      |
| `hsr_rviz_default.launch.xml`              | RViz visualization, with `environment:=gazebo` or `environment:=realworld`          |
