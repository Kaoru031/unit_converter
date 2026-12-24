# SPDX-FileCopyrightText: 2026 Kaoru031
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class UnitConverter(Node):
    def __init__(self):
        super().__init__('converter')
        self.sub = self.create_subscription(
            Float64,
            '/temperature/celsius',
            self.cb,
            10,
        )
        self.pub_f = self.create_publisher(Float64, '/temperature/fahrenheit', 10)
        self.pub_k = self.create_publisher(Float64, '/temperature/kelvin', 10)

    def cb(self, msg):
        c = msg.data
        msg_f = Float64()
        msg_f.data = c * 9.0 / 5.0 + 32.0
        self.pub_f.publish(msg_f)

        msg_k = Float64()
        msg_k.data = c + 273.15
        self.pub_k.publish(msg_k)


def main():
    rclpy.init()
    node = UnitConverter()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
