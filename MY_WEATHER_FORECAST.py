import datetime
import calendar
now = datetime.datetime.now()
city = input("Enter Your City's Name")
temp = float(input("Enter Today's Temperature <in Celsius>"))
print(city)
print(now)
print(calendar.calendar(now.year))
print(temp)
if temp>35:
    print("It's a hot day!")
elif temp>25:
    print("It's a warm day!") 
elif temp>17:
    print("It's a cool day!")
else:   
    print("It's not a hot day!")
