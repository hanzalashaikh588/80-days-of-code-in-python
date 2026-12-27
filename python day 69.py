class ParentClass:
    def parent_method(self):
        print("this is the parent method1")

class ChildClass(ParentClass):
    def parent_method(self):
        print("john2002")
        super().parent_method()
    def Child_method(self):
        print("this is the child method2")
        super().parent_method()

child_object = ChildClass()
child_object.Child_method()
child_object.parent_method()

class Student:
    def __init__(self,name,grade):
        self.name = name 
        self.grade = grade

class Parent(Student):
    def __init__(self,name,kid,grade):
        super().__init__(name,grade)
        self.kid = kid

p1 = Parent("jack","adam",10)
s1 = Student("adam",10)

print(p1.name)
print(p1.kid)
print(p1.grade)
print(s1.name)
print(s1.grade)

#example
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print("Hello, I am", self.name)


class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)  # Calls Person.__init__()
        self.grade = grade

    def greet(self):
        super().greet()  # Calls Person.greet()
        print("I study in grade", self.grade)


student = Student("John", 16, 10)
student.greet()




