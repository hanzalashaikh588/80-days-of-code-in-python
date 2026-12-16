# class methods as alternative constructors
# in oops a constructor is a special method that is automatically executed
# when an object is created from a class. alt or additional. Constructors
# are used when intial values or type of value differs from the initial or base values
# provided by the default construtor.
class employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # using class method as additional to make code shorter and cleaner

    @classmethod
    def fromstr(cls, string):
        return cls(string.split("-")[0], string.split("-")[1])


e1 = employee("ali", 15000)
print(e1.name)
print(e1.salary)

string = "jack-12000"
# e2 = employee(string.split("-")[0], string.split("-")[1])   #og method using string.split
e2 = employee.fromstr(string)
print(e2.name)
print(e2.salary)


class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @classmethod
    def fromstr(cls, string):
        return cls(string.split("-")[0], string.split("-")[1])


s1 = student("ali", 457)
print(s1.name)
print(s1.marks)
string = "hamza-365"
s2 = student.fromstr(string)
print(s2.name)
print(s2.marks)
