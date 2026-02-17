import sys
import math

boost_used = False

while True:
    x, y, next_x, next_y, next_dist, next_angle = [int(i) for i in input().split()]
    opponent_x, opponent_y = [int(i) for i in input().split()]

    # 🎯 Aim slightly ahead to reduce wide turns
    target_x = next_x - next_angle * 3
    target_y = next_y

    thrust = 100

    # 🚀 Better BOOST condition
    if not boost_used and abs(next_angle) < 3 and next_dist > 5000:
        print(f"{next_x} {next_y} BOOST")
        boost_used = True
        continue

    # 🛑 Hard turn
    if abs(next_angle) > 90:
        thrust = 0

    # ⚠ Medium turn
    elif abs(next_angle) > 45:
        thrust = 70

    # 🎯 Close to checkpoint
    elif next_dist < 1200:
        thrust = 50

    print(f"{target_x} {target_y} {thrust}")
