import matplotlib.pyplot as plt
import numpy as np

plt.style.use("dark_background")
o=np.linspace(0,2*np.pi,1000)
r=np.sin(5*o)
x,y=r*np.cos(o),r*np.sin(o)
plt.scatter(x,y,c=o,cmap='plasma',s=.9)
# plt.plot(x, y, color='red')
plt.axis("equal")
plt.show()




plt.style.use("seaborn-v0_8-poster")
print(plt.style.available)
t=np.linspace(0,8*np.pi,1000)
r=np.linspace(0,1,1000)
# x,y=r*np.cos(o),r*np.sin(o)
plt.figure(figsize=(6,6))
plt.subplot(projection="polar")
# plt.scatter(t,r,c=t,cmap='plasma',s=9)
plt.plot(t, r, color='red')

plt.show()