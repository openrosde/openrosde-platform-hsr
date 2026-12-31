cmake_minimum_required(VERSION 3.10)
project(openrosde_hsr_launch)

find_package(ament_cmake REQUIRED)

# Install the launch files and the maps.
install(DIRECTORY config launch
  DESTINATION share/${PROJECT_NAME}
)

# Install the scripts that give RViz the model and the parameters of MoveIt, which its launch file runs.
install(PROGRAMS scripts/print_moveit_model.py scripts/write_moveit_parameters.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
