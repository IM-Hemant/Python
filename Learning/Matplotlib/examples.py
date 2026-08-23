import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

x = np.linspace(0,10,20)
y = x * x
z = x + y

# line graph
plt.subplot(3,2,1)
plt.plot(x,y)
plt.title('Line graph')

# scatter plot
plt.subplot(3,2,2)
plt.scatter(x,y)
plt.title('Scatter graph')

# histogram plot
plt.subplot(3,2,3)
plt.hist(x,y)
plt.title('Histogram graph')

# bar plot
plt.subplot(3,2,4)
plt.bar(x,y)
plt.title('Bar graph')

#fill plot
plt.subplot(3,2,5)
plt.fill(x,y)
plt.title('Fill graph')


plt.tight_layout()
plt.show()