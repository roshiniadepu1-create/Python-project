import pandas as pd
df=pd.DataFrame({
    "Name":["Roshini","Sahaja","priya"],
    "Age":[20,21,22],
    "City":["Hyderabad","Bangalore","Chennai"],
    "Marks":[85,80,90]
})
print(df[df["Marks"]>80])
