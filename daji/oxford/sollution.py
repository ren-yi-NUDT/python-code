from matplotlib import pyplot as plt
import datetime

with open('C:/Users/Lenovo/Desktop/daji/oxford/Oxford.txt',"r") as f:
    lines=f.readlines()
    year_month=[]
    tmax=[]
    suntime=[]
    date=[]
    for line in lines[7:]:
        valid_data=line.split()
        year=valid_data[0]
        month=valid_data[1]
        year_month.append(datetime.datetime.strptime((year+'-'+month),'%Y-%m'))
        tmax.append(float(valid_data[2].strip('*')))
        if not line[6].startswith('-'):
            suntime.append(float(line[6]))
            date.append(datetime.datetime.strptime((year+'-'+month),'%Y-%m'))

plt.plot(year_month,tmax,label="max temperature",color="red")
plt.plot(date,suntime,label="sun hours",color='blue')
plt.legend(loc='upper right')
plt.show()
