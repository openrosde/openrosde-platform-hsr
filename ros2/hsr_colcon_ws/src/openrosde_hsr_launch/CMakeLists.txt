cmake_minimum_required(VERSION 3.10)
project(openrosde_hsr_launch)

find_package(ament_cmake REQUIRED)

# Install the launch files and the settings of RViz.
install(DIRECTORY config launch
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
