# Robot Motion Control & Odometry Subscriber (ROS)

This package has been prepared to satisfy two mandatory tasks:

## 1) Robot Motion Control (Mandatory)

The node performs the following behaviors in order:

1. The robot moves **forward**
2. It **stops after 5 seconds**
3. It **rotates 90 degrees** in place
4. It **stops again**

### Technical Requirements
- The `/cmd_vel` topic is used
- A `geometry_msgs/Twist` message is published

### Topics / Message Types
- **Publish**: `/cmd_vel`
- **Message type**: `geometry_msgs/Twist`

## 2) Odometry Subscriber (Mandatory)

The node listens to the following topic and prints the robot’s position/orientation information to the terminal:

- Topic: `/odom`
- Message type: `nav_msgs/Odometry`

Information printed to the terminal:
- **X**
- **Y**
- **Yaw (heading)**

### Topics / Message Types
- **Subscribe**: `/odom`
- **Message type**: `nav_msgs/Odometry`

## Installation

This project is designed as a ROS (catkin) package.

```bash
cd ~/catkin_ws/src
# add the package here (clone / copy)
cd ~/catkin_ws
catkin_make
source devel/setup.bash
