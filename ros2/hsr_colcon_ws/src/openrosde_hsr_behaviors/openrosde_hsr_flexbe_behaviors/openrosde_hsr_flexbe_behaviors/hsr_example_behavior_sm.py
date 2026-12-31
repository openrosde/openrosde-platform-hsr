#!/usr/bin/env python3
# -*- coding: utf-8 -*-

###########################################################
#               WARNING: Generated code!                  #
#              **************************                 #
# Manual changes may get lost if file is generated again. #
# Only code inside the [MANUAL] tags will be kept.        #
###########################################################

"""
Define HSR Example Behavior.

Example of a FlexBE behavior that implements looping navigation for a Toyota HSR (Human Support Robot).
The robot loops between two waypoints in the apartment world, with a configurable wait time at each waypoint.

Created on Wed Dec 30 2026
@author: Lotfi El Hafi
"""


from flexbe_core import Autonomy
from flexbe_core import Behavior
from flexbe_core import ConcurrencyContainer
from flexbe_core import Logger
from flexbe_core import OperatableStateMachine
from flexbe_core import PriorityContainer
from flexbe_core import initialize_flexbe_core
from flexbe_states.wait_state import WaitState
from openrosde_flexbe_states.navigate_to_pose_state import NavigateToPoseState

# Additional imports can be added inside the following tags
# [MANUAL_IMPORT]
from openrosde_flexbe_states.navigate_to_pose_state import Waypoint
# [/MANUAL_IMPORT]


class HsrExampleBehaviorSM(Behavior):
    """
    Define HSR Example Behavior.

    Example of a FlexBE behavior that implements looping navigation for a Toyota HSR (Human Support Robot).
    The robot loops between two waypoints in the apartment world, with a configurable wait time at each waypoint.
    """

    def __init__(self, node):
        super().__init__()
        self.name = 'HSR Example Behavior'

        # parameters of this behavior
        self.add_parameter('wait_time', 1.0)

        # references to used behaviors
        initialize_flexbe_core(node)

        # Additional initialization code can be added inside the following tags
        # [MANUAL_INIT]

        # [/MANUAL_INIT]

        # Behavior comments:

    def create(self):
        # x:633 y:190, x:83 y:190
        _state_machine = OperatableStateMachine(outcomes=['finished', 'failed'])
        _state_machine.userdata.waypoint_1 = Waypoint(x=3.2, y=2.0, theta=1.57)
        _state_machine.userdata.waypoint_2 = Waypoint(x=0.0, y=0.0, theta=0.0)

        # Additional creation code can be added inside the following tags
        # [MANUAL_CREATE]

        # [/MANUAL_CREATE]
        with _state_machine:
            # x:225 y:74
            OperatableStateMachine.add('MoveToWaypoint1',
                                       NavigateToPoseState(),
                                       transitions={'arrived': 'WaitAtWaypoint1', 'failed': 'failed'},
                                       autonomy={'arrived': Autonomy.Off, 'failed': Autonomy.Off},
                                       remapping={'waypoint': 'waypoint_1'})

            # x:225 y:274
            OperatableStateMachine.add('MoveToWaypoint2',
                                       NavigateToPoseState(),
                                       transitions={'arrived': 'WaitAtWaypoint2', 'failed': 'failed'},
                                       autonomy={'arrived': Autonomy.Off, 'failed': Autonomy.Off},
                                       remapping={'waypoint': 'waypoint_2'})

            # x:553 y:74
            OperatableStateMachine.add('WaitAtWaypoint1',
                                       WaitState(wait_time=self.wait_time),
                                       transitions={'done': 'MoveToWaypoint2'},
                                       autonomy={'done': Autonomy.Off})

            # x:553 y:274
            OperatableStateMachine.add('WaitAtWaypoint2',
                                       WaitState(wait_time=self.wait_time),
                                       transitions={'done': 'MoveToWaypoint1'},
                                       autonomy={'done': Autonomy.Off})

        return _state_machine

    # Private functions can be added inside the following tags
    # [MANUAL_FUNC]

    # [/MANUAL_FUNC]
