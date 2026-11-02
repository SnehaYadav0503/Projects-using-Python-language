#Digital Time and Resource Calculator
Time = int(input("Enter time in seconds: "))
time = int(Time)

if Time >= 86400:
    Days = Time // 86400
    Time = Time % 86400
else:
    Days = 0

if Time >= 3600:
    Hours = Time // 3600
    TIme = Time % 3600
else:
    Hours = 0

if Time >= 60:
    Minutes = Time // 60
    Time = Time % 60
else:
    Minutes = 0


session = time // 2700
remaining_time = time % 2700

print(f"{time} seconds = {Days} days {Hours} hours {Minutes} minutes {Time} seconds")
print(f"Number of complete session: {session}, and leftover time {remaining_time} seconds")


    
