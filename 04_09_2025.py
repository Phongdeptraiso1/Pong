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
if __name__ == '__main__':
    bt62()

