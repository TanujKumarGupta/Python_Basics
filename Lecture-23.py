import time
currtime=time.strftime("%H:%M:%S")
hour=time.strftime("%H")
print(currtime)
if(int(hour)<12):
    print("good morning")
elif(int(hour)<20):
    print("good afternoon")
else:
    print("good night")
'''
Code	Meaning	Example
%d	Day	15
%m	Month	06
%Y	Year (4 digits)	2026
%y	Year (2 digits)	26
%H	Hour (24-hour)	14
%I	Hour (12-hour)	02
%M	Minutes	30
%S	Seconds	45
%p	AM/PM	PM
%B  month
'''
print(time.strftime("%d"))
'''
from datetime import datetime

date = "15/06/2026"
d = datetime.strptime(date, "%d/%m/%Y")

print(d.year)   # 2026
print(d.month)  # 6
print(d.day)    # 15
'''