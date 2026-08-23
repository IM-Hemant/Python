import numpy as np
import pandas as pd

x = ['a','b','c','d','e']
x2 = ['a','b','c','d','e']
y = [1,2,3,4,5,]
z = {1:'a',2:'b',3:'c',4:'d',5:'e'}

#Creating series of data x
a = pd.Series(data = x, index = y)
print(a)

#Dictionary into series
d = pd.Series(z)
print(d)

#Adding two array with same elements
b = pd.Series(y,x)
c = pd.Series(y,x2)
print(b+c)

#printind indec from the element value
print(b['c'])

#slicing *a[start : END]
print(b['c':'e'])



