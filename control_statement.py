# a=1
# while True:
#     if a%5==0 and a%6==0:
#         print(a)
#         break
#     a+=1 

num=int(input("Enter the number :"))
a=int(input("Enter the first number :"))
b=int(input("Enter the second number :"))

i=a
print("Multiplication table of {num} from {a} and {b}:")

while i<=b:
    print(f"{num}*{i}={num*i}")
    i+=1 