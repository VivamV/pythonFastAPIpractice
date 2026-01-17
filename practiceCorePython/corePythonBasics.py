#1.indentation
# 1️⃣ Python vs JS vs C++


# Concept	      Python	     JavaScript	    C++
# Semicolon	      ❌ No	         ✅ Yes	     ✅ Yes
# Types	          Dynamic	      Dynamic	    Static
# Braces {}	      ❌ No	         ✅ Yes	     ✅ Yes
# Blocks	      Indentation	   {}	        {}


# ⚠️ Indentation is LAW in Python

#2.how to print something,like console.log
print("Hello world")

#3.varibales
x = 10
name = "Varun"
is_active = True

# check type
print("type of x",type(x))

#4.input output
name = input("Enter your name: ")
print("Hello", name)

#5.Conditions (if-else)
age = 20

if age >= 18:
    print("Adult")
else:
    print("Minor")

#6.loops
#for loop
for i in range(5):
    print(i)
# equivalent to->for (let i = 0; i < 5; i++) {}

#while loop
i = 0
while i < 5:
    print(i)
    i += 1

#7.Lists(JS arrays)
arr = [1, 2, 3, 4]
arr.append(5)
# Access methods
# arr[0]
# arr[-1]   # last element

#8.Dictionaries->think of Js objects/maps
user = {
    "id": 1,
    "name": "Varun",
    "isAdmin": True
}
print(user["name"])


#9.Functions 
def add(a, b):
    return a + b

result = add(3, 5)
print(result)

#10.file structure
# main.py
# utils.py

# from utils import add->aise import kar sakte hain,bas uss utils file mei export kardena add function ko

#11.Tuples ,Tuples vs lists
point = (10, 20)
# point[0] = 5  error

# When tuples are used in real apps

# 1.DB records

# 2.Function returns multiple values

# Configs

def get_user():
    return (1, "Varun", True)

id, name, is_active = get_user()

# 12.sets
# Sets 
# What is a set?

# No duplicates

# Unordered

# Very fast lookup (like HashSet in C++)

ids = {1, 2, 3, 3, 4}
print(ids)   # {1,2,3,4}

visited_users = set()

visited_users.add(101)
visited_users.add(101)   # ignored

# 13.List Comprehensions (Python Magic)
# instead of this
squares1 = []
for i in range(5):
    squares1.append(i * i)
# do this->
squares2 = [i * i for i in range(5)]
print(squares2)

# with conndition
evens = [i for i in range(10) if i % 2 == 0]
print("evens",evens)

#dictionary comprhension
nums = [1, 2, 3]
square_map = {x: x*x for x in nums}
print("square map",square_map)


# 14.try catch
try:
    x = int("abc")
except ValueError:
    print("Invalid number")

# try:
#     x = int("abc")
# except ValueError as :
#     print("Invalid number")

try:
    result = 10 / 0
except ZeroDivisionError:
    print("Divide by zero")
except Exception as e:
    print(e)

#finally
try:
    print("finally try")
    # file = open("data.txt")
finally:
    print("finally")
    # file.close()

#15.None
# Python’s version of:
# JS → null
# C++ → nullptr

x = None

# Check:

if x is None:
    print("Empty")

# Use is, NOT ==

# 16.Functions-Advanced
# default arguments

def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Varun")

# Keyword arguments
def create_user(name, age):
    print(name, age)

create_user(age=24, name="Varun")

# 17 *args & **kwargs (VERY IMPORTANT)
# *args (like rest operator)
def add(*numbers):
    print(numbers)
    return sum(numbers)

print("add",add(1, 2, 3, 4))

# its like->function add(...nums) {}

# **kwargs (key-value pairs)
def user_info(**data):
    print(data)

# {'name': 'Varun', 'age': 24}

print("kwargs",user_info(name="Varun", age=24))

#18.Pythonic loops
users = ["A", "B", "C"]

for index, user in enumerate(users):
    print(index, user)

#19 Why Python feels slower than C++

# Interpreted

# Dynamic typing

# But:

# Fast dev

# Used with C-extensions (NumPy, Pandas)

# Async solves scalability

#20.OOPS in python
















