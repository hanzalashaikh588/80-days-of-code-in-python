# dir , __dict__ and help methods
#The dir methods returns a list of all the availible attributes and methods
#for an object.
x = [1 , 2 , 3]
print(dir(x))
y = ("harry")
print(dir(y))
print(y.__format__)

# __dict__ attribute returns a dictionary representation
# of an objects attributes.

class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

p1 = person("john",35)
print(p1.__dict__)

 # the help function is used to get help documentation for an object.
print(help(person))