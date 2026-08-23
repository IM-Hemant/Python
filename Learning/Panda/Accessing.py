import numpy as np
import pandas as pd


A1 = [1,2,3,4]
B1 = [5,6,7,8]
C1 = [0,9,8,7]
D1 = [6,5,4,3]
E1 = [7,8,9,0]

df = pd.DataFrame([A1,B1,C1,D1,E1],['a','b','c','d','e'],['W','X','Y','Z'])
print(df)