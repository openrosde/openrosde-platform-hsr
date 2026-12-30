cmake_minimum_required(VERSION 3.10)
project(openrosde_hsr_launch)

find_package(ament_cmake REQUIRED)

# Install the launch files and the settings of RViz.
install(DIRECTORY config launch
  DESTINATION share/${PROJECT_NAME}
)

# Install the script that prints the model of MoveIt, which the launch file of RViz runs.
install(PROGRAMS scripts/print_moveit_model.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
