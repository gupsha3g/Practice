
num = []
def add(val):
    for i in range(len(val)-1):
        if val[i] > val[i+1]:
            num.append(val[i])
        else:
            num.append(val[i+1])
    return print(num)

add([6,7,98,1])
add([4,5,2,1,10])

num = [0]
def value(val):
    for i in range(len(val) -1):
        if val[i] > val[i+1]:
            num.append(val[i])
        else:
            num.append(val[i+1])
    print(num)
    

value([34,22])
value([34,22,56,98])

import matplotlib.pyplot as plt 
import pandas as pd 

data = pd.read_csv("/home/ros22/Downloads/battery_test.csv")

plt.show()



plt.xlabel("time")
plt.ylabel("voltage")

