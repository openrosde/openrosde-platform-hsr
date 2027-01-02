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

# Check the plain HSR in its default setups only, and run every check even when an earlier one fails.
# A single lap of the example behavior is enough, since the apartment world runs far slower than real time without a graphics card.
OPENROSDE_HSR_EXIT_CODE=0
case "$1" in
  hsr-ros1)
    bash "${OPENROSDE_HSR_CI_DIR}/check-example-behavior.bash" 1 || OPENROSDE_HSR_EXIT_CODE=1
    ;;
  hsr-ros2)
    bash "${OPENROSDE_HSR_CI_DIR}/check-ros2-robot.bash" || OPENROSDE_HSR_EXIT_CODE=1
    bash "${OPENROSDE_HSR_CI_DIR}/check-example-behavior.bash" 1 || OPENROSDE_HSR_EXIT_CODE=1
    ;;
  *)
    echo "Skipping the checks of the HSR, since the setup is '$1'."
    ;;
esac
exit "${OPENROSDE_HSR_EXIT_CODE}"
