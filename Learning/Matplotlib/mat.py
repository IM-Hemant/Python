import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

x = np.linspace(0,10,20)
y = x * x
z = x + y

plt.plot(x,y)

# to display plot use show() not print
#plt.show()

# to display two plots
plt.plot(x,y,x,x)

# to label axis
plt.xlabel('x-axis')
plt.ylabel('y-axis')

# to add title for the graph
plt.title('linegraph')
plt.show()
