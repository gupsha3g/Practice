"""def hcf():
    factor_a = []
    factor_b = []
    arg = 12
    arg_b = 18

    temp = arg
    temp_b = arg_b

    for i in range(2, temp +1):
        while temp%i == 0:
            factor_a.append(i)
            temp//=i
    print(factor_a)
    
    for i in range(2, temp_b+1):
        while temp_b%i == 0:
            factor_b.append(i)
            temp_b//=i
    print(factor_b)
    temp_list = factor_b.copy()

    hcf = 1
    for i in factor_a:
        if i in temp_list:
            hcf *= i
            temp_list.remove(i)

    print("hcf is:",hcf)

    return factor_b, factor_a, hcf"""

#2nd
def add2(a,b):
    
    return print(a+b)

#add2(2,3)
#3rd
def add3(a,b,c):
   return print(a+b+c)

#add3(2,3,4)

#4th

def greatest(a,b):
    if a>=b:
        high_value = a
        return print(high_value)
        
    else:
        low_value = b
        print(low_value)
        return print("output is:",low_value)
    

#reatest(2,8)

#5

def is_divisible(a,b):

    if a % b == 0:
        return print(True) 
    else:
        return print(False)
    
#is_divisible(4,2)



#6th

def average(my_list):
    avg = sum(my_list)/ len(my_list)
    return print(avg)

#average([2,3,4])    


#7th fibonacci sequence 


def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
         return fib(n - 1) + fib(n-2)

#fib(4)

#8th 

def maxi(a):
    return print(max(a))

#maxi([3,4,5,12])
"""max_list = []
def my_list(a):
    for i in range(len(a) -1):
        if a[i] > a[i +1]:
            print(max_list.append(i))
    return print(max_list)

my_list([3,4,5,61,0,2])"""

#mylist = [54,670,2,3,1,2,56, 57557]
mylist = [5, 100, 3, 200, 4]
list_ = mylist.copy()

def max_num(a):
    list_ = a.copy()
    for i in range(len(list_) -1):
        if list_[i] > list_[i+1]:
            list_[i +1], list_[i] = list_[i], list_[i+1]
    print(list_[-1])

#max_num([5,100,3,200,4])

def max_numb(a):
    list_ = a.copy()
    for item, value in enumerate(list_[:-1]):
        if list_[item] < list_[item + 1]:
            list_[item+1],list_[item] = list_[item], list_[item + 1]
    print("Index:", item, "value:", list_[0])
    print(list_)

""" for i in range(len(list_) -1):
        if list_[i] < list_[i + 1]:
            list_[i+1], list_[i] = list_[i], list_[i+1]"""


#max_numb([32,34,5,6,1,2,3])   

def rever(a):
    rever_list = []
    for i in range(1, len(a) +1):
        rever_list.append(a[-i])
    return print(rever_list)

#rever([2,56,78])

"""a = [7,8,9]
for i in range(1, len(a) +1):
    print(a[-i])"""
        
my = [3,2,1,6]
my_ = my.copy()

for i in range(len(my_) - 1):
    if my_[i] > my_[i +1]:
        my_[i ], my_[i+1] = my_[i+1], my_[i]
    elif my_[i]< my_[i +1]:
        my_[i+1] ,  my_[i ]= my_[i], my_[i+1]

    print(my_)





