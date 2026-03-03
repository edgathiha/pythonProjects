import datetime, bday_messages as bdm

today = datetime.date.today()
next_birthday = datetime.date(today.year,11,13)

days_away = next_birthday - today
if today == next_birthday:
    print(bdm.random_message)
else:
    print(f'My next birthday is {days_away.days} days away!')

released_date = datetime.date(1996, 3,22)
days_since_released = today - released_date
print(f"It has been {days_since_released.days} days since resident evil 1 released.")

total_months = (today.year - released_date.year) * 12 + (today.month - released_date.month)
if today.day < released_date.day:
    total_months-= 1
print(f"It has been {total_months} months since resident evil 1 released.")

years = today.year - released_date.year
print(f"It has been {years} years since resident evil 1 released.")
