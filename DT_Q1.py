from datetime import datetime
from datetime import date
print(datetime.now())
print(date.today().year)
print(date.today().month)
print(date.today().isocalendar().week)
print(date.today().weekday())
print(date.today().strftime("%j"))
print(date.today().strftime("%d"))
print(date.today().strftime("%A"))
