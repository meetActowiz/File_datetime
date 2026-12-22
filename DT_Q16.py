from datetime import date

def addYears(d,year):
    return d.replace(year = d.year + year)
print(addYears(date(2015,1,1), -1))