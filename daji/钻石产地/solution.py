from matplotlib import pyplot as plt
from mpl_toolkits.basemap import Basemap
from pylab import mpl
mpl.rcParams['font.sans-serif']= ['SimHei']
ma = Basemap(projection='robin', lon_0=0, resolution='c')   
ma.drawcoastlines(linewidth=0.25)               #绘制海岸线
ma.drawcountries(linewidth=0.25)                #绘制国界线
ma.drawmapboundary(fill_color=(0.8, 0.95, 1.0)) #画出地图边界，并填充背景（海洋）
ma.fillcontinents(color=(1,0.9,0.7),lake_color=(0.8, 0.95, 1.0),zorder=0)

with open('钻石产地\钻石产地.txt','r',errors='ignore') as f:
    lines=f.readlines()
    for line in lines[1:]:
        line=line.split(',')
        country=line[0].strip(' ')
        place=line[1].strip(' ')
        lat=float(line[2])
        lon=float(line[3].strip(' '))
        print(lat,lon)
        longitude,latitude=ma(lon,lat)
        longitude1,latitude1=ma(lon+3,lat+3)
        plt.scatter(longitude,latitude,color='red',s=10)
        plt.text(longitude1,latitude1,f"{place}({country})",fontsize=5)
plt.show()

        
    
    
