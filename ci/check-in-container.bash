#!/bin/bash

# This script runs the checks of the Toyota HSR platform inside the container of a setup, as part of the CI of OpenRoSDE.
# 'ci/run-extension-checks.bash' of the core runs it once the workspaces of the setup are built and sourced, in the container that 'ci/test-ros-workspaces.bash' disconnected from every network.
#
# Usage: bash ./ci/check-in-container.bash <robot-setup>
#
# <robot-setup>: The setup that the CI tests, which activates this platform, such as 'hsr-ros1' or 'hsr-ros2'.

################################################################################

# Resolve the folder of the checks.
OPENROSDE_HSR_CI_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Check the plain HSR on ROS 2 only, since the platform has no check of its own on ROS 1.
case "$1" in
  hsr-ros2)
    bash "${OPENROSDE_HSR_CI_DIR}/check-ros2-robot.bash"
    ;;
  *)
    echo "Skipping the check of the HSR on ROS 2, since the setup is '$1'."
    ;;
esac
