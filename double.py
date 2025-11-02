number=int(input("Enter a number: "))
print("the number that you have entered is:",number)
if number>50:
    print("The number is greater than 50")
    if number%2==0:
        print("The number is even")
    else :
        print("The number is odd")
else:
    print("The number is less than or equal to 50")