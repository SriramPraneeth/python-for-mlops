"""3.  Given a number of seconds (e.g., 98765)
, convert it to days, hours, minutes, seconds and print
a readable string."""

time_in_sec = 98765

days, sec_after_days = divmod(time_in_sec, (60 * 60 * 24))

hours, sec_after_hours = divmod(sec_after_days, (60 * 60))
minutes, seconds = divmod(sec_after_hours, (60))

print(f" {days} day , {hours} hours , {minutes} minutes , {seconds} seconds")
