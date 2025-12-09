from numpy import *
import pandas as pd

f = open('C:\\Computer Science\\prak19\\time.csv', 'r', encoding='utf-8')
lines = f.readlines()
f.close()

lines = lines[1:]

list1 = []
list2 = []
list3 = []
list4 = []
list5 = []

for line in lines:
    parts = line.strip().split(',')
    list1.append(parts[0])
    list2.append(float(parts[1]))
    list3.append(float(parts[2]))
    list4.append(float(parts[3]))
    list5.append(float(parts[4]))

list_data = [list2, list3, list4, list5]

df = pd.DataFrame(list_data)
df = df.T

distances = [100, 500, 1000, 3000]

for i in range(len(distances)):
    df[i] = distances[i] / df[i]

df.insert(0, 'Спортсмени', list1)

df.to_csv('C:\\Computer Science\\prak19\\speed.csv', sep=',', encoding='utf-8', index=False)
print(df)