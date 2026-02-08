import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from math import sin, cos

from robot_base import motion
from robot_base import odometry
from robot_base import motors


class RobotBaseNode(Node):
    def __init__(self):
        super().__init__('robot_base')

        self.create_subscription(
            Twist,
            '/cmd_vel',
            self.cmd_vel_callback,
            10
        )

        self.odom_pub = self.create_publisher(
            Odometry,
            '/odom',
            10
        )

        self.create_timer(0.05, self.publish_odom)

        self.get_logger().info("Robot base ROS node started")

    def cmd_vel_callback(self, msg):
        linear = msg.linear.x
        angular = msg.angular.z

        left = linear - angular
        right = linear + angular

        max_val = max(abs(left), abs(right))
        if max_val > 1.0:
            left = left / max_val
            right = right / max_val

        motors.set_wheels(left, right)

    def publish_odom(self):
        odometry.update()

        msg = Odometry()
        msg.header.frame_id = "odom"
        msg.child_frame_id = "base_link"

        msg.pose.pose.position.x = odometry.x / 100.0
        msg.pose.pose.position.y = odometry.y / 100.0
        msg.pose.pose.position.z = 0.0

        msg.pose.pose.orientation.z = sin(odometry.theta / 2.0)
        msg.pose.pose.orientation.w = cos(odometry.theta / 2.0)

        self.odom_pub.publish(msg)


def main():
    rclpy.init()
    node = RobotBaseNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    motors.stop()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
