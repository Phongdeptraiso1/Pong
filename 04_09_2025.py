import random
from math import sqrt

def bt1(a,b,c:float):
    return max(a,b,c)

def bt2(*args):
    return sum(args)

def bt3(s):
    return s[::-1]

def bt4(n):
    if n==0:
        return 1
    else:
        return n*bt4(n-1)
        
def bt5(n:int)->bool:
    if n<2:
        return False
    for so in range(2,int(sqrt(n))+1):
        if n % so == 0:
            return False
    return True
    
def bt61():
    N=int(input('Nhập số bất kì:'))
    if N<2:
        print(f'Không có số nguyên tố nào nhỏ hơn {N}')
    else:
        for i in range(2,N):
            if bt5(i):
                print(i, end=", ")
                
def bt62():
    x=int(input("Nhập số nguyên bất kì:"))
    if x<=0:
        print('Không có số nguyên tố nào')
    else:
        count=0
        num=2
        while count<x:
            if bt5(num):
                print(num, end=", ")
                count+=1
            num+=1
            
def bt7():
    result_list = []
    for n in range(6,1000):
        sum=0
        for i in range(1,n):
            if n % i == 0:
                sum+=i
        if sum==n:
            result_list.append(n)
    print(f'all perfect number that less than 1000 consist of {result_list}')
    
def bt8():
    given_string = str(input("Nhập một chuỗi bất kì:"))
    print("-------------------------")
    empty_list = []
    count=0
    present_string  = given_string.lower()
    for char in present_string:
        if char.isalpha() and (char not in empty_list):
            count+=1
            empty_list.append(char)
    if count==26:
        print("The given string is a pangram")
    else:
        print("The given string is not a pangram")
if __name__ == '__main__':

