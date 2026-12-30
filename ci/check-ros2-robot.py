#!/usr/bin/env python3

"""Check the Toyota HSR on ROS 2, as 'ci/check-ros2-robot.bash' starts it in Gazebo, with no network.

It checks, with a timeout:
- that the controller manager runs the controllers of the arm, the gripper, the head, and the base,
- that the laser, the inertial sensor, the camera of the hand, and the depth camera of the head publish,
- that MoveIt plans and executes motions of the arm, and of the arm with the base, through the action '/move_group', to named poses of the SRDF,
- that the gripper opens and closes,
- and that the base follows a velocity forwards, sideways, and in rotation, then stops.

Usage: check-ros2-robot.py [--timeout <seconds>]
"""

import argparse
import math
import os
import sys
import time
import xml.etree.ElementTree as ElementTree

import rclpy
from ament_index_python.packages import get_package_share_directory
from builtin_interfaces.msg import Duration
from control_msgs.action import FollowJointTrajectory
from controller_manager_msgs.msg import ControllerManagerActivity
from geometry_msgs.msg import Twist
from moveit_msgs.action import MoveGroup
from moveit_msgs.msg import Constraints
from moveit_msgs.msg import JointConstraint
from moveit_msgs.msg import MoveItErrorCodes
from nav_msgs.msg import Odometry
from rclpy.action import ActionClient
from rclpy.parameter import Parameter
from rclpy.qos import DurabilityPolicy
from rclpy.qos import QoSProfile
from sensor_msgs.msg import Image
from sensor_msgs.msg import Imu
from sensor_msgs.msg import JointState
from sensor_msgs.msg import LaserScan
from sensor_msgs.msg import PointCloud2
from trajectory_msgs.msg import JointTrajectoryPoint

CONTROLLERS = {
    "arm_trajectory_controller",
    "gripper_controller",
    "head_trajectory_controller",
    "joint_state_broadcaster",
    "omni_base_controller",
}

# Named poses of the SRDF with their planning group, in the order of the motions, where 'whole_body' moves the base too.
POSES = (
    ("neutral", "arm"),
    ("go", "arm"),
    ("whole_body_testing_1", "whole_body"),
    ("neutral", "arm"),
)

# Joints that the SRDF names in its poses and that are fixed in the robot description.
FIXED_JOINTS = {"wrist_ft_sensor_frame_joint"}

SENSOR_TOPICS = {
    "/scan": LaserScan,
    "/imu/data": Imu,
    "/hand_camera/image_raw": Image,
    "/head_rgbd_sensor/rgb/image_rect_color": Image,
    "/head_rgbd_sensor/depth_registered/rectified_points": PointCloud2,
}

# Velocities of the base in m/s and rad/s, with the direction that it drives in, in its own frame.
BASE_VELOCITIES = {"forwards": (0.2, 0.0, 0.0), "sideways": (0.0, 0.2, 0.0), "in rotation": (0.0, 0.0, 0.5)}

# Largest error of a joint after a motion, in radians or meters, and smallest motion of the base in each direction, in meters or radians.
JOINT_TOLERANCE = 0.05
BASE_MOTION = 0.3

# The base rests once it moves less than this, in meters or radians, over this many messages of the odometry and this many seconds.
REST_TOLERANCE = 0.005
REST_MESSAGES = 10
REST_SECONDS = 1.0


class RobotCheck:
    def __init__(self, timeout):
        self.timeout = timeout
        self.node = rclpy.create_node("hsr_ros2_check", parameter_overrides=[Parameter("use_sim_time", value=True)])
        self.joints = {}
        self.sensors = set()
        self.odometry = None
        self.odometry_count = 0
        # The joints of the base come from the odometry, which only the joint states of MoveIt hold.
        for topic in ("/joint_states", "/whole_body_moveit/joint_states"):
            self.node.create_subscription(JointState, topic, lambda message: self.joints.update(zip(message.name, message.position)), 10)
        self.node.create_subscription(Odometry, "/odom", self.read_odometry, 10)
        self.base_velocity = self.node.create_publisher(Twist, "/omni_base_controller/cmd_vel", 10)
        # The controllers are read from this topic, since every client of the service '/controller_manager/list_controllers' receives the answers to all of them, and a flood of answers pushes those of the spawners out of their queues.
        self.active_controllers = set()
        self.node.create_subscription(ControllerManagerActivity, "/controller_manager/activity", self.read_activity, QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
        self.move_group = ActionClient(self.node, MoveGroup, "/move_group")

    def wait_for(self, condition, what):
        end = time.monotonic() + self.timeout
        while not condition():
            if time.monotonic() > end:
                raise RuntimeError(f"Waited {self.timeout} s in vain for {what}.")
            rclpy.spin_once(self.node, timeout_sec=0.1)

    def wait_for_result(self, future, what):
        self.wait_for(future.done, what)
        return future.result()

    def read_activity(self, message):
        self.active_controllers = {controller.name for controller in message.controllers if controller.state.label == "active"}

    def read_odometry(self, message):
        pose = message.pose.pose
        self.odometry = (pose.position.x, pose.position.y, 2.0 * math.atan2(pose.orientation.z, pose.orientation.w))
        self.odometry_count += 1

    def check_controllers(self):
        self.wait_for(lambda: CONTROLLERS <= self.active_controllers, "the controllers " + ", ".join(sorted(CONTROLLERS)))
        print("Every controller of the arm, the gripper, the head, and the base runs.")

    def move_to(self, pose, group):
        srdf = os.path.join(get_package_share_directory("hsrb_moveit_config"), "config", "hsrb.srdf")
        states = [state for state in ElementTree.parse(srdf).getroot().iter("group_state") if state.get("name") == pose and state.get("group") == group]
        target = {joint.get("name"): float(joint.get("value")) for joint in states[0].iter("joint") if joint.get("name") not in FIXED_JOINTS}
        goal = MoveGroup.Goal()
        goal.request.group_name = group
        goal.request.allowed_planning_time = 10.0
        goal.request.num_planning_attempts = 5
        goal.request.max_velocity_scaling_factor = 0.5
        goal.request.max_acceleration_scaling_factor = 0.5
        constraints = [JointConstraint(joint_name=name, position=position, tolerance_above=0.01, tolerance_below=0.01, weight=1.0) for name, position in target.items()]
        goal.request.goal_constraints = [Constraints(joint_constraints=constraints)]
        self.wait_for(self.move_group.server_is_ready, "the action '/move_group'")
        handle = self.wait_for_result(self.move_group.send_goal_async(goal), f"the answer to the goal '{pose}'")
        if not handle.accepted:
            raise RuntimeError(f"MoveIt refused the goal '{pose}'.")
        code = self.wait_for_result(handle.get_result_async(), f"the end of the motion to '{pose}'").result.error_code.val
        if code != MoveItErrorCodes.SUCCESS:
            raise RuntimeError(f"The motion to '{pose}' failed with the MoveIt error code {code}.")
        self.wait_for(lambda: all(abs(self.joints.get(name, 1e9) - position) < JOINT_TOLERANCE for name, position in target.items()), f"the joints to reach '{pose}'")
        print(f"The group '{group}' reached '{pose}'.")

    def check_gripper(self):
        client = ActionClient(self.node, FollowJointTrajectory, "/gripper_controller/follow_joint_trajectory")
        self.wait_for(client.server_is_ready, "the action of the gripper")
        for position in (1.0, 0.1):
            goal = FollowJointTrajectory.Goal()
            goal.trajectory.joint_names = ["hand_motor_joint"]
            goal.trajectory.points = [JointTrajectoryPoint(positions=[position], velocities=[0.0], time_from_start=Duration(sec=2))]
            handle = self.wait_for_result(client.send_goal_async(goal), "the answer of the gripper")
            if not handle.accepted:
                raise RuntimeError(f"The gripper refused to move to {position}.")
            self.wait_for_result(handle.get_result_async(), "the end of the motion of the gripper")
            self.wait_for(lambda target=position: abs(self.joints.get("hand_motor_joint", 1e9) - target) < JOINT_TOLERANCE, f"the gripper to reach {position}")
        print("The gripper opened and closed.")

    def check_sensors(self):
        for topic, message_type in SENSOR_TOPICS.items():
            self.node.create_subscription(message_type, topic, lambda _, topic=topic: self.sensors.add(topic), 10)
        self.wait_for(lambda: self.sensors == set(SENSOR_TOPICS), "the sensors " + ", ".join(SENSOR_TOPICS))
        print("The laser, the inertial sensor, and the cameras of the hand and of the head publish.")

    def check_base(self):
        self.wait_for(lambda: self.odometry is not None, "the odometry on '/odom'")
        for direction, (forwards, sideways, rotation) in BASE_VELOCITIES.items():
            start = self.odometry
            velocity = Twist()
            velocity.linear.x, velocity.linear.y, velocity.angular.z = forwards, sideways, rotation

            def motion():
                self.base_velocity.publish(velocity)
                x, y = self.odometry[0] - start[0], self.odometry[1] - start[1]
                yaw = math.remainder(self.odometry[2] - start[2], 2.0 * math.pi)
                driven = {"forwards": x * math.cos(start[2]) + y * math.sin(start[2]), "sideways": y * math.cos(start[2]) - x * math.sin(start[2]), "in rotation": yaw}
                return driven[direction] > BASE_MOTION

            self.wait_for(motion, f"the base to drive {direction}")
        self.stop_base()
        print("The base drove forwards, sideways, and in rotation, and stopped.")

    def stop_base(self):
        rest = {"pose": self.odometry, "count": self.odometry_count, "since": time.monotonic()}

        def stopped():
            self.base_velocity.publish(Twist())
            x, y, yaw = (value - start for value, start in zip(self.odometry, rest["pose"]))
            if max(abs(x), abs(y), abs(math.remainder(yaw, 2.0 * math.pi))) > REST_TOLERANCE:
                rest.update(pose=self.odometry, count=self.odometry_count, since=time.monotonic())
            return self.odometry_count - rest["count"] >= REST_MESSAGES and time.monotonic() - rest["since"] > REST_SECONDS

        self.wait_for(stopped, "the base to stop")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=float, default=120.0)
    arguments = parser.parse_args()
    rclpy.init()
    check = RobotCheck(arguments.timeout)
    try:
        check.check_controllers()
        check.check_sensors()
        for pose, group in POSES:
            check.move_to(pose, group)
        check.check_gripper()
        check.check_base()
    except RuntimeError as error:
        print(f"Error: {error}")
        return 1
    print("The Toyota HSR runs on ROS 2 with its controllers, its sensors, and MoveIt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
