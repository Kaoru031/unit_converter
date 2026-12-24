#!/bin/bash
# SPDX-FileCopyrightText: 2026 Kaoru031
# SPDX-License-Identifier: BSD-3-Clause

set -e

dir=~
[ "$1" != "" ] && dir="$1"

cd "$dir/ros2_ws"
source /opt/ros/jazzy/setup.bash
colcon build --packages-select unit_converter
source install/setup.bash

ros2 run unit_converter converter &
NODE_PID=$!
sleep 2

ros2 topic echo /temperature/fahrenheit --once > /tmp/conv_f.log &
SUB_PID=$!
sleep 1

ros2 topic pub --once /temperature/celsius std_msgs/msg/Float64 "{data: 100.0}"
wait $SUB_PID || true

kill $NODE_PID || true
cat /tmp/conv_f.log
grep "212.0" /tmp/conv_f.log
