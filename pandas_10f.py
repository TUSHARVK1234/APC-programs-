import pandas as pd


data = {
    'Name': ['omkar', 'shivam', 'ayush'],
    'Age': [25, 30, 35],
    'City': ['pbn', 'Lur', 'kop']
}
df = pd.DataFrame(data)

print("DataFrame:\n", df)

print("Head:\n", df.head())

print("Tail:\n", df.tail())

print("Info:")
df.info()

print("Describe:\n", df.describe())

print("Using loc:\n", df.loc[1]) 
print("Using iloc:\n", df.iloc[2])  

print("Drop column 'City':\n", df.drop('City', axis=1))

grouped = df.groupby('City')
print("Group by City:\n", grouped['Age'].mean())

df_with_nan = pd.DataFrame({'A': [1, None, 3], 'B': [4, 5, None]})
print("Fill NA:\n", df_with_nan.fillna(0))