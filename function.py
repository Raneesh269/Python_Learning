# create a function to check whether a number is odd or even 

# def check(c):
#     if c%2==0:
#         print("Number is even")
#     else:
#         print("Number is odd")
# c=int(input("Enter the number:"))
# check(c)      

# write a funtion to find the factorial of a number

# def factorial(num):
#     fact=1
#     for k in range(1,num+1):
#         fact=fact*k
#     return fact
# num=int(input("Enter the number :"))    
# print(f"Factorial of {num} is", factorial(num))


# def nameage(name,age):
#     print("Hi, I am",name,"and my age is",age)
# nameage(name="krish",age=45)
# nameage(age=45,name="krish")

# def greeting(name,age):
#     print("my name is",name,"and my age is",age)
# greeting(name="Raneesh",age=23)  
# greeting(age=23,name="shiva")   

def fun(num):
    if num==1:
        return[1]
    else:
        return[num]+fun(num-1)
print(fun(5))    
  


        