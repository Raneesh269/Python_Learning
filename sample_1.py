items=[("laptops",7,24000),("mobiles",1,12000),("camera",3,40000)]
print(sum(stock for _,stock,_ in items)) 
print(sorted(items,key=lambda p:p[1]))