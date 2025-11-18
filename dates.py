from datetime import datetime

bugun = datetime.now()
# print(bugun)
# print(bugun.day)
# print(bugun.month)
# print(bugun.year)
# print(bugun.minute)
# print(bugun.hour)
# print(bugun.second)

# print(bugun.strftime('%A'))
# print(bugun.strftime('%a'))


# sana = datetime(2008, 7, 15)
# print(sana)
# print(sana.strftime('%B'))

print(f"bugun sana {bugun.day}, {bugun.month} - oy, {bugun.year} - yil")

birthDay = datetime(1900, 12, 25)

print(f"Men {birthDay.year} - yil {birthDay.day} - {birthDay.strftime('%B')} kuni tug'ilganman")