import calendar

p = input("month or year?")
if p == "year":
    year = int(input("Enter the year: "))
    print("\n📅 Calendar for", year)
    print(calendar.calendar(year))
elif p == "month":
    month = int(input("Enter the month (1-12): "))
    year2 = int(input("enter year: "))
    print("\n📅 Calendar for", calendar.month_name[month], year2)
    print(calendar.month(year2, month))
