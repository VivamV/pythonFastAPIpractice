#__init__ ->constructor

class User:
    role = "USER"   # class variable

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello {self.name}"

u = User("Varun", 24)
print(u.name)
print(u.greet())
print(u.role)
User.role = "ADMIN"
print(u.role)
# self ≈ this
# Must be passed explicitly

#inheritance
# class Admin(User):
#     def delete_user(self):
#         print("User deleted")

# admin = Admin("Varun",24)
# print(admin.greet())
# admin.delete_user()

#concept1->method overrriding
class Admin(User):
    def greet(self):
        return super().greet() + " (Admin)"

admin = Admin("Varun",24)
print(admin.greet())

# concept2-> Private Members (Python Style)

# Python does NOT have true private like C++.

# Convention:

# class User:
#     def __init__(self):
#         self._internal = "protected"
#         self.__secret = "private"


# _var → protected (by convention)

# __var → name mangling

# Access:

# u._User__secret

# ⚠️ Not recommended, just know it exists.

#3. Static Methods & Class Methods

class MathUtils:
    @staticmethod
    def add_num(a,b):
        return a+b

print("static metohd calling",MathUtils.add_num(2,3))

class User1:
    role = "USER"

    @classmethod
    def change_role(cls, new_role):
        cls.role = new_role

User1.change_role("ADMIN")
print(User.role)

#4.Magic / Dunder Methods (🔥 Python Power)
# These make Python classes feel “built-in”
class User2:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name
    

u=User2("karan")
print(u) #karan

#5.type hints
# def add(a: int, b: int) -> int:
#     return a + b
# Python won’t enforce types, but:

# IDE help

# Production safety

# FastAPI validation

