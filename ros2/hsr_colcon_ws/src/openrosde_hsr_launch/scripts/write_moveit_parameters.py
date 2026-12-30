#!/usr/bin/env python3

"""Write the kinematics solvers and the joint limits of MoveIt as a parameter file of ROS 2, and print its path.

MoveIt gets both from the YAML files of 'hsrb_moveit_config', which its launch file reads, while RViz loads a parameter file alone.
RViz times a Cartesian path itself, so without these limits it would move the robot at others than MoveIt does.
The license of 'hsrb_moveit' reserves its files for the members of a community, so this repository holds no copy of them, and reads them when RViz starts.

Usage: write_moveit_parameters.py
"""

import os
import tempfile

import yaml
from ament_index_python.packages import get_package_share_directory

CONFIG_DIRECTORY = os.path.join(get_package_share_directory("hsrb_moveit_config"), "config")
PARAMETER_FILE = os.path.join(tempfile.gettempdir(), "openrosde_hsr_moveit_parameters_%d.yaml" % os.getuid())


def read(name):
    with open(os.path.join(CONFIG_DIRECTORY, name), encoding="utf-8") as file:
        return yaml.safe_load(file)


parameters = {
    "robot_description_kinematics": read("kinematics.yaml"),
    "robot_description_planning": read("joint_limits.yaml"),
}

# Replace the file at once, so that a second RViz that starts now never reads half of it.
with tempfile.NamedTemporaryFile("w", dir=os.path.dirname(PARAMETER_FILE), delete=False, encoding="utf-8") as file:
    yaml.safe_dump({"/**": {"ros__parameters": parameters}}, file)
os.replace(file.name, PARAMETER_FILE)

print(PARAMETER_FILE, end="")
