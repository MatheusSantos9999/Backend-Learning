"""
Demonstrates working with local time structs, formatting, and sleep loops in Python.

Demonstra o uso de estruturas de hora local, formatação e laços com sleep em Python.
"""

import time

print()

current_time = time.localtime()
print(current_time)
print()

# Extract individual fields from the time struct
year = current_time.tm_year
month = current_time.tm_mon
day = current_time.tm_mday
hour = current_time.tm_hour
minutes = current_time.tm_min
seconds = current_time.tm_sec
weekday = current_time.tm_wday
day_of_year = current_time.tm_yday

print("Year:", year)
print("Month:", month)
print("Day:", day)
print("Hour:", hour)
print("Minutes:", minutes)
print("Seconds:", seconds)
print("Weekday:", weekday)
print("Day of year:", day_of_year)
print()

print("Day:", day, "Month:", month, "Year:", year)
print("Hour:", hour, "Minute:", minutes, "Second:", seconds)
print("Day of year:", day_of_year, "Weekday:", weekday)
print()

# Compute a target timestamp 5 seconds ahead of the current local time
start_time = time.localtime()
target_epoch = time.mktime(start_time)  # Convert struct_time to seconds since epoch
target_epoch += 5
end_time = time.localtime(target_epoch)
print(start_time)
print(target_epoch)
print(end_time)

while True:
    local_time = time.localtime()  # Capture current local time
    formatted_time = time.strftime("%H:%M:%S %p", local_time)  # Format time struct as string
    print(formatted_time)
    time.sleep(1)

    # Stop once the 5-second window has elapsed
    if time.mktime(local_time) >= target_epoch:
        break
