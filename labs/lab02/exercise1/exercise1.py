# Lab 02 Exercise 1: Mall Parking

import math

def time_to_minutes(hour, minute):
    return hour * 60 + minute

def calculate_parking_fee(minutes_parked):
    if minutes_parked <= 15:
        return 0
    else:
        extra_hours = math.ceil((minutes_parked - 60) / 60)
        fee = 3 + extra_hours * 2
        if fee > 20:
            fee = 20
        return fee

# Car 1
plate1 = "WXY 1234"
entry_hour1 = 8
entry_minute1 = 50
exit_hour1 = 9
exit_minute1 = 2

entry_in_minutes1 =time_to_minutes(exit_hour1, exit_minute1)-time_to_minutes(entry_hour1, entry_minute1)
fee1 = calculate_parking_fee(entry_in_minutes1)

print(f"{plate1}: {entry_in_minutes1} min, RM{fee1:.2f}")

# Car 2
plate2 = "BKT 88"
entry_hour2 = 10
entry_minute2 = 0
exit_hour2 = 12
exit_minute2 = 30

entry_in_minutes2 = time_to_minutes(exit_hour2, exit_minute2)-time_to_minutes(entry_hour2, entry_minute2)
fee2 = calculate_parking_fee(entry_in_minutes2)

print(f"{plate2}: {entry_in_minutes2} min, RM{fee2:.2f}")

# Car 3
plate3 = "SAB 7701"
entry_hour3 = 9
entry_minute3 = 15
exit_hour3 = 20
exit_minute3 = 40

entry_in_minutes3 = time_to_minutes(exit_hour3, exit_minute3)-time_to_minutes(entry_hour3, entry_minute3)
fee3 = calculate_parking_fee(entry_in_minutes3)

print(f"{plate3}: {entry_in_minutes3} min, RM{fee3:.2f}")
