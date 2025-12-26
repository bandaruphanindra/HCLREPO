import datetime
from datetime import timedelta
x = datetime.datetime.now()
print(x.year)
print(x.strftime("%A"))
print(x.today())
print(x.timestamp())
print(x.astimezone())
print(x + timedelta(days=-10))