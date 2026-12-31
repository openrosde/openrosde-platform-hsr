# openrosde_hsr_behaviors

The `openrosde_hsr_behaviors` directory contains the FlexBE behavior package for the Toyota HSR (Human Support Robot) platform on ROS 2.

- Maintainer: Lotfi El Hafi ([lotfi@coarobo.com](mailto:lotfi@coarobo.com)).
- Author: Lotfi El Hafi ([lotfi@coarobo.com](mailto:lotfi@coarobo.com)).

## Usage

Start the FlexBE behavior engine and WebUI:

```shell
ros2 launch openrosde_launch flexbe_webui_default.launch.xml
```

The behavior moves the robot with Nav2, so start the bringup and the navigation first.

## Behaviors

| Behavior | Description |
| --- | --- |
| `HSR Example Behavior` | Example looping navigation between two waypoints of the simulated apartment, which a real robot must never run |

## External Resources

- FlexBE Behavior Engine: [https://github.com/FlexBE/flexbe_behavior_engine](https://github.com/FlexBE/flexbe_behavior_engine)
- FlexBE WebUI: [https://github.com/FlexBE/flexbe_webui](https://github.com/FlexBE/flexbe_webui)
