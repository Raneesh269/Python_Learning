
# for num in range(1,6):
#     for st in range(1,num+1):
#         print("*",end=" ")
#     print(" ")    




    # 1
    # 2 3
    # 4 5 6
    # 7 8 9 10
    # 11 12 13 14 15

# num=1
# rows=5
# for s in range(rows):
#     for r in range(s+1):
#         print(num,end=" ")
#         num+=1
#     print(" ")


"""
7
14 13
21 20 19
28 27 26 25
"""

# rows=4
# num=counter=7
# for r in range(1,rows+1):
#     for c in range(r):
#         print(num,end=" ")
#         num-=7
#     num=counter*14
#     counter+=7
#     print("")    


"""
1
2 6
3 7 10
4 8 11 13
5 9 12 14 15
"""

# rows=int(input("Enter no.of rows :"))
# for r in range(1,rows+1):
#     num=r
#     d=rows-1
#     for c in range(r):
#         print(num,end=" ")
#         num+=d
#         d-=1
#     print(" ")


"""
A
B C
D E F
G H I J
K L M N O
"""

# rows=5
# a=65
# for r in range(rows):
#     for c in range(r+1):
#         print(chr(a),end=" ")
#         a+=1
#     print(" ")    

"""
A
A B
A B C
A B C D
A B C D E
"""

my_list=["apple","hard","work","orange"]
for f in my_list:
    if f[0] in "aeiou":
        new_list=new_list + [f]
    print("my_list=",new_list)