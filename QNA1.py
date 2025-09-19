# print elements from a given list present at odd index positions

# my_list=[1,3,6,10,7,14,5]
# print(my_list[1::2])
# print("Elements in odd index position") 


# check a number is prime or not

num=int(input("Enter a number :"))
flag=True
if num >1:
    for k in range(2,int(num//2)+1):
        if num%k==0:
            flag=False
            print(num,"is not a prime number")
            break
        if flag:
            print(num,"is a prime number")
else:
    print(num,"is not a prime number")            



