"""age = 18
has_ticket = True

if age >= 17:
    if has_ticket:
        print("You can watch the movie.")
    else:
        print("You need a ticket.")
else:
    print("You are too young.")"""


a=int(input("Enter the number :"))
b=int(input("Enter the number :"))
print("1.Add\n2.Sub\n3.Multiply")
choice=int(input("Enter your choice :"))
if choice==1:
    print(a+b)
elif choice==2:
    print(a-b)
elif choice==3:
    print(a*b)
else:
    print("Invalid input")          