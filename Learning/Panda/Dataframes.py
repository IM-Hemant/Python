import numpy as np
import pandas as pd

A =[1,2,3,4]
B =[5,6,7,8]
C =[9,0,1,2]
D =[3,4,5,6]
E =[7,8,9,0]

#creating data frame *pd.DataFrame([DATA],ROWS,COLUMNS)
df = pd.DataFrame([A,B,C,D,E],['a','b','c','d','e'],['W','X','Y','Z'])
print("___DATAFRAME created ")
print(df)


#CREATINF and DELETING rows and columns in dataframes


#creating columns
df['P'] = df['Y'] + df['Z']
print("____After creating new column P")
print(df)

#deleting a row    inplace used to permanent delete
df.drop('e' ,inplace=True)
print("____After deleting row e")
print(df)

#deleting a column ,require to give axis  inplace used to permanent delete
df.drop('P',axis=1 ,inplace=True)
print("_____After deleting column P")
print(df)