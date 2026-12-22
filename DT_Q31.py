from datetime import datetime

d = "22-12-2026"
print(datetime.strptime(d, "%d-%m-%Y").timestamp())