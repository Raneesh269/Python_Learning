# Keep asking the user to enter the numbers and add them.Stop when the user enters 0.


# total=0
# while True:
#     num=int(input("Enter the number :"))
#     if num==0:
#         break
#     total+=num
# print("sum of entered number:",total)




# Take an integer and calculate the sum of its digits using a while loop.
# Example: 1234 --> 10.


num=int(input("Enter a number :"))
total=0
counter=0
s=str(num)
length=len(s)
while counter<length:
    total+=int(s[counter])
    counter+=1
print("Sum of individual digits is : ",total)


