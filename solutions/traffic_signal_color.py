"""3894. Traffic Signal Color (Easy)

Approach: Check the timer value against each signal range.
Time: O(1)  Space: O(1)
"""


def traffic_signal(timer):
    return "Green" if timer == 0 else "Orange" if timer == 30 else "Red" if 30 < timer <= 90 else "Invalid"
