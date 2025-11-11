"""age = 18
has_ticket = True

if age >= 17:
    if has_ticket:
        print("You can watch the movie.")
    else:
        print("You need a ticket.")
else:
    print("You are too young.")"""


# a=int(input("Enter the number :"))
# b=int(input("Enter the number :"))
# print("1.Add\n2.Sub\n3.Multiply")
# choice=int(input("Enter your choice :"))
# if choice==1:
#     print(a+b)
# elif choice==2:
#     print(a-b)
# elif choice==3:
#     print(a*b)
# else:
#     print("Invalid input")          

# counter=1
# c=0
# while True:
#     if counter%6==0 and counter%7==0:
#         c=c+1
#         print(counter)
#     if c==3:    
#         break
#     counter+=1

counter=1
num=0
a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
c=int(input("Enter the no.of times to repeat:"))
while True:
    if counter%6==0 and counter%7==0:
        num=num+1
        print(counter)
    if num==c:    
        break
    counter+=1