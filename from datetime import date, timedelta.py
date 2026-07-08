from datetime import date, timedelta

today = date.today()
next_wednesday = today + timedelta(days=6)

n = today
while n <= next_wednesday:
    if n == next_wednesday:
        print(f"{n}: PV")
    else:
        print(f"{n}: PV tomorrow trust me bro")
    n += timedelta(days=1)