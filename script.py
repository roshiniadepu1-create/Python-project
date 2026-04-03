import pandas as pd
#df=pd.DataFrame({
    #"Name":["Roshini","Sahaja","priya"],
    #"Age":[20,21,22],
    #"City":["Hyderabad","Bangalore","Chennai"],
    #"Marks":[85,80,90]
#})
#print(df[df["Marks"]>80])
#data={
 #   "Name":['A','B',None],
  #  "Age":[20,None,23],
   # "Marks":[85,90,None],
    #"height":[5.5,None,6.0]
#}
#df=pd.DataFrame(data)
#print(df.isnull())
#df['Marks'].fillna(df['Marks'].mean(), inplace=True)
#df['Age'].fillna(df['Age'].median(), inplace=True)
#df['height'].fillna(df['height'].min(), inplace=True)
#df.dropna(inplace=True)
#print(df)
import matplotlib.pyplot as plt
names=['A','B','C','D']
Marks=[85,90,78,92]
plt.scatter(names,Marks)
plt.xlabel('Names')
plt.ylabel('Marks')
plt.title(' Marks of students')
plt.show()