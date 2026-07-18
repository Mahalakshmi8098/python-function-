def palindrome(num):
    temp=num
    rev=0
    while num>0:
        digit=num%10
        rev=rev*10+digit
        num=num//10
        if temp==rev:
            print("palindrome")

        else:
            print("not palindrome")
num=int(input("Enter the number:"))
palindrome(num)