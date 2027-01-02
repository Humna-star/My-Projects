import matplotlib.pyplot as plt
x = [0,5,10,15,20,25,30]
y1 = [0,10,20,30,40,50,60]
y2 = [0,20,40,60,80,100,120]
plt.plot(x,y1,linestyle='dashed',marker='D')
plt.plot(x,y2,linestyle='dashed',marker='D')
plt.title('Velocity-Time Graph')
plt.xlabel('Velocity (m/s)')
plt.ylabel('Time (s)')
plt.xlim(5,25)
plt.ylim(10,100)
plt.legend
plt.show()