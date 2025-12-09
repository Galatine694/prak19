import pandas as pd
import json

def find_largest_divisor(n):
    for i in range(int(n**0.5), 1, -1):
        if n % i == 0:
            return i
    return 1

f = open('C:\\Computer Science\\prak19\\cif.txt', 'r', encoding='utf-8')
list1 = []

for lines in f:
    x = int(lines.strip())
    list1.append(x)

f.close()

m = pd.Series(list1)

divisors = [find_largest_divisor(num) for num in list1]
m2 = pd.Series(divisors)

result = {'числа': m.tolist(), 'дільники': m2.tolist()}

with open('C:\\Computer Science\\prak19\\masiv.json', 'w', encoding='utf-8') as file:
    json.dump(result, file, ensure_ascii=False, indent=2)

print(m2)