#!/bin/bash

# This script checks that the Toyota HSR runs on ROS 2 with its controllers, its sensors, and MoveIt, as part of the CI of OpenRoSDE.
# It starts 'ci/hsr_ros2_check.launch.xml', the robot in Gazebo without a window.
# The ROS client 'ci/check-ros2-robot.py' then checks the controllers and the sensors, plans and executes motions of the arm, and of the arm with the base, through '/move_group', opens and closes the gripper, and drives the base.
# It starts nothing in a container with a network interface other than the loopback that is up, so that only the simulated robot can move, as in the container of the CI, which is disconnected from every network before any check runs.
# 'ci/check-no-motion.bash' of the core allows its launch file, since 'ci/allowed-simulation-launches.txt' names it.
#
# Usage: bash ./ci/check-ros2-robot.bash [timeout]
#
# [timeout]: Seconds that each step of the check may wait for the nodes.
#            Default value is '120'.

################################################################################

# Resolve the folder of the checks, and name the timeout.
OPENROSDE_HSR_CI_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OPENROSDE_HSR_CHECK_TIMEOUT="$1"
if [ -z "${OPENROSDE_HSR_CHECK_TIMEOUT}" ]; then
  OPENROSDE_HSR_CHECK_TIMEOUT=120
fi

# Refuse to start any node while a network interface other than the loopback is up, whose flags carry 'IFF_UP' (0x1).
# An entry of '/sys/class/net/' without flags, such as 'bonding_masters', is no interface.
for OPENROSDE_HSR_NETWORK_INTERFACE_DIR in /sys/class/net/*; do
  OPENROSDE_HSR_NETWORK_INTERFACE="$(basename "${OPENROSDE_HSR_NETWORK_INTERFACE_DIR}")"
  if [ "${OPENROSDE_HSR_NETWORK_INTERFACE}" = "lo" ] || [ ! -f "${OPENROSDE_HSR_NETWORK_INTERFACE_DIR}/flags" ]; then
    continue
  fi
  if (( $(cat "${OPENROSDE_HSR_NETWORK_INTERFACE_DIR}/flags") & 0x1 )); then
    echo "Error: The network interface '${OPENROSDE_HSR_NETWORK_INTERFACE}' is up, so this check starts no node: run it in a container without network, as the CI does."
    exit 1
  fi
done

################################################################################

# Keep the discovery of ROS 2 on the loopback, in a domain of its own.
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export ROS_DOMAIN_ID=77
unset ROS_STATIC_PEERS

# Start the robot in a process group of its own, run the client against it, print the end of its log when the check failed, before the shutdown fills it, and stop every node of the launch file by stopping the group.
echo "Starting the Toyota HSR on ROS 2 in Gazebo, with no network..."
OPENROSDE_HSR_EXIT_CODE=0
OPENROSDE_HSR_LAUNCH_LOG_FILE="$(mktemp /tmp/openrosde-hsr-gazebo-XXXXXX.log)"
setsid ros2 launch "${OPENROSDE_HSR_CI_DIR}/hsr_ros2_check.launch.xml" < /dev/null > "${OPENROSDE_HSR_LAUNCH_LOG_FILE}" 2>&1 &
OPENROSDE_HSR_LAUNCH_PID=$!
timeout "$((OPENROSDE_HSR_CHECK_TIMEOUT * 3))" python3 "${OPENROSDE_HSR_CI_DIR}/check-ros2-robot.py" --timeout "${OPENROSDE_HSR_CHECK_TIMEOUT}" || OPENROSDE_HSR_EXIT_CODE=1
if [ "${OPENROSDE_HSR_EXIT_CODE}" -ne 0 ]; then
  echo "End of the log of 'ci/hsr_ros2_check.launch.xml':"
  tail -n 80 "${OPENROSDE_HSR_LAUNCH_LOG_FILE}"
fi
kill -INT -- "-${OPENROSDE_HSR_LAUNCH_PID}" > /dev/null 2>&1
for _ in $(seq 1 30); do
  kill -0 -- "-${OPENROSDE_HSR_LAUNCH_PID}" > /dev/null 2>&1 || break
  sleep 1
done
kill -KILL -- "-${OPENROSDE_HSR_LAUNCH_PID}" > /dev/null 2>&1
rm -f "${OPENROSDE_HSR_LAUNCH_LOG_FILE}"
exit "${OPENROSDE_HSR_EXIT_CODE}"
