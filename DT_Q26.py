from calendar import month, monthrange
from datetime import date, timedelta

d = date.today()
if d.month+6>12:
    d = d.replace(year=d.year + 1)
    if d.month == 12:
        d = d.replace(month = 6)
    else:
        d = d.replace(month = 12 - d.month)
else:
    d = d.replace(month = d.month + 6)
print(d)