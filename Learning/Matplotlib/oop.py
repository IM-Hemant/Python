# OBJECT ORIENTED PLOTS
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

x = np.linspace(0,10,20)
y = x * x
z = x + y

# creating an object oriented plots
fig = plt.figure() #create a house/window
axes = fig.add_axes([0.1,0.1,0.8,0.8]) # crate room /graph
axes.plot(x,y) # put furniture in room / draw line
plt.title('creating an object oriented plot')
plt.show()


# Multiple plots
fig = plt.figure()
x1 = fig.add_axes([0.1,0.1,0.8,0.8])
x1.plot(x,y)
x2 = fig.add_axes([0.3,0.3,0.3,0.3])
x2.plot(y,x)
plt.title('Multiple plots')
plt.show()


# Subplots using OOP
fig , axes = plt.subplots(1,2)
axes[0].plot(x,y)
axes[1].plot(y,x)
plt.tight_layout()
plt.title('Subplots using OOP')
plt.show()
