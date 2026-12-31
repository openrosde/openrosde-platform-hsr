#!/usr/bin/env python3

"""Print the model of the Toyota HSR that MoveIt plans with, which RViz needs too.

The launch file of the maker adds three joints to the robot description, 'odom_x', 'odom_y', and 'odom_t', so that MoveIt plans the motions of the base with those of the arm.
It gives this model to its own nodes alone, while the topic '/robot_description' holds the robot without these joints, with which RViz would stop at the first state of the robot that MoveIt publishes.

Usage: print_moveit_model.py [description-package] [description-file]
"""

import os
import sys
import xml.etree.ElementTree as ElementTree

from ament_index_python.packages import get_package_share_directory

sys.path.append(os.path.join(get_package_share_directory("hsrb_moveit_config"), "launch"))
import robot_description  # noqa: E402

DESCRIPTION_PACKAGE = sys.argv[1] if len(sys.argv) > 1 else "hsrb_description"
DESCRIPTION_FILE = sys.argv[2] if len(sys.argv) > 2 else "hsrb4s.urdf.xacro"

model = robot_description.parse_xacro(os.path.join(get_package_share_directory(DESCRIPTION_PACKAGE), "robots", DESCRIPTION_FILE))
print(ElementTree.tostring(robot_description.add_joints_and_links(model), encoding="unicode"))
