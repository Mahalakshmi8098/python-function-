def factorial(num):
    fact=1
    for i in range(1,num+1):
        fact=fact*1
        print("factorial=",fact)

num=int(input("Enter the number:"))
 
factorial(num)