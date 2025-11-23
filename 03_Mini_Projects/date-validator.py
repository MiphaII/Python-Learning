try:
    day_str = input("Enter a day (1-31): ")
    day = int(day_str)

except ValueError:
    print("Invalid input. Please enter a valid integer for the day.")
    input("Enter a valid Number for the day")
    exit()

try:
    month_str = input("Enter a month (1-12): ")
    month = int(month_str)
except ValueError:
    print("Invalid input. Please enter a valid integer for the month.")
    input("Enter a valid Number for the month")
    exit()

try:
    year_str = input("Enter a year: ")
    year = int(year_str)
except ValueError:
    print("Invalid input. Please enter a valid integer for the year.")
    input("Enter a valid Number for the year")
    exit()

    # Here, day, month and year are all integers

if day <= 0 or month <= 0 or year <= 0:
    print("ERROR, Day, Month and Year must be positive")
    exit()

    # Here the day, month and year are all positive

if day < 1 or day > 31:
    print("ERROR: Day must be bewteen 1 and 31")
    exit()

if month < 1 or month > 12:
    print("ERROR, Month must be between 1 and 12")
    exit()

# Here the day and the month are in valid ranges

max_days = 31

if month in [4, 6, 9, 11]:
    max_days = 30
elif month == 2:
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        max_days = 29
    else:
        max_days = 28

if day > max_days:
    print(f"ERROR: The month {month} in the year {year} does not have {day} days.")
    exit()
else:
    print(f"The date {day}/{month}/{year} is valid.")
