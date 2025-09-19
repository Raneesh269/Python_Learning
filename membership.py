# fruits=["apple","banana","orange","grape","kiwi"]
# for f in fruits:
#     if f[0]=="a" or f[0]=="e" or f[0]=="i" or f[0]=="o" or f[0]=="u":
#          print(f)

fruits = ["apple", "banana", "orange", "grape", "kiwi"]

for f in fruits:
    if f[0] in "aeiou":
        print(f)

        