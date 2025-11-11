from abc import ABC,abstractmethod
class A(ABC):
     @abstractmethod
     def display(self):
        pass
class B(A):
    def display(self):
        print("hello")
        pass 
class C(A):
    def display(self):
        print("hi broo") 
             
ob=B()
ob1=C()
ob.display()  
ob1.display()      