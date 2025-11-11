# class students:
#     institute="Oneteam"  #class variable

#     def getdetails(self,a,b):
#         print(self)
#         self.name=a
#         self.course=b

# std1=students()  #object creation
# std2=students()         

# std1.getdetails("Raneesh","Python")    #assigning value to objects
# std2.getdetails("Shiva","Java")
# print(students.institute)     #assessing class variables
# print(std1.name) 

#__init__

# class students:
#     institute="Oneteam"

#     def __init__(self,a,b):
#         print(self)
#         self.name=a
#         self.course=b

# std1=students("Raneesh","Java")
# std2=students("Shiva","python") 
# print(students.institute)
# print(std1.name)    


class Vehicle:
    count=0
    def rc_details(self,color,owner,brand,model):  
        self.color=color
        self.owner=owner
        self.brand=brand
        self.model=model 

class Cars(Vehicle):
    def __init__(self,gear,power,door):
        Vehicle.count+=1
        self.transmission=gear
        self.power=power
        self.door=door

    def display_details(self):
        print("Owner : ",self.owner)
        print("Model : ",self.brand+" "+self.model)
        print("Power : ",self.power)

car1=Cars("Manual","131 bph",5)

car1.rc_details("Red","Raneesh kk","Mahindra","Thar Roxs")
car1.display_details()

print(Vehicle.count)    