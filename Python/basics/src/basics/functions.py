# Arguments, scope, lambda, recursion

# a: positional-only
# b=2: positional-only, default is 2
# c=3: positional or keyword
# *args: ariable positional (collects extra positional arguments)
# d: keyword-only
# e=5: keyword-only, default is 5
# **kwargs: variable keyword (Collects extra keyword arguments)

# / seperates positional-only parameters from the remaining parameters
# * means that all parameters after it must be passed using their names.

def params(a, b=2, /, c=3, *args, d, e=5, **kwargs):
    print('a =', a)
    print('b =', b)
    print('c =', c)
    print('args =', args)
    print('d =', d)
    print('e =', e)
    print('kwargs =', kwargs)
params("hello", 3, 6, 23, 12, 4, d=34, name="Trupti", age=21)

params(*[1, 2], d=4, **{"e": 5}) # Unpacking

def add(item, bag=None): # never user bag=[] as a default
    bag = [] if bag is None else bag
    bag.append(item)
    return bag

# Scope lookup order (LEGB): Local, Enclosing, Global, Built-in

# Local scope - A variable created inside a function is local to that function
def greet():
    name = "Trupti"
    print(name)
greet()
# print(name) # NameError: name 'name' is not defined

# Global scope - A variable created outside function is globally accessible within its module
name = 'Trupti'
def greet2():
    print(name)
greet2()

# Enclosing scope
def outer():
    name = 'Trupti'
    def inner():
        print(name)        
    inner()
outer()

# Built-in scope - python has some predifined names that you can use without defining them
print('Hello')
len([1, 2, 3, 4])
max([10, 20, 30])
sum([1, 2, 3])

# global
count = 0
def inc():
    global count # without this UnboundLocalError
    count += 1
inc()
inc()
inc()

print(count)

# When python sees count += 1, it treats count as a local variable, but you're trying to read it before assigning a local value
# Use global when you want to reassign or modify a global variable from inside a function

# nonlocal
def outer2():
    count2 = 0
    def inner2():
        nonlocal count2;
        count2 += 1
    inner2()
    inner2()
    print(count2)
outer2()

# Closure - it is a function that remembers variables from the function in which it was created even after that outer function has finished executing

def counter():
    n = 0
    def step():
        nonlocal n
        n += 1
        return n
    return step

my_counter = counter()
print(my_counter())
print(my_counter())
print(my_counter())

# Lambda function - It is simply a small anonymouse function
square = lambda x: x * x
print(square(3))

def sqaure2(x):
    return x * x
print(sqaure2(5))

# lambda arguments: expression
add = lambda a, b: a + b
print(add(10, 20))

users = [
    {"name": "Rahul", "age": 22},
    {"name": "Asha", "age": 20},
    {"name": "Priya", "age": 22},
    {"name": "Neha", "age": 20}
]

sorted_users = sorted(users, key=lambda u: (u['age'], u['name']))

for user in sorted_users:
    print(user)

# You want to sort students:
#   First by age (ascending)
#   If ages are ages are equal, by name (alphabetically)

# Understanding recursion - It means a function calling itself
def countdown(n):
    if n == 0: # base case
        print('Done!')
        return
    print(n)
    countdown(n - 1)
countdown(5)

from functools import cache

#Python provides a built-in decorator through functools called cache.Memoization solves this problem by remembering previously calculated results.

@cache
def fib(n: int) -> int:
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)
print(fib(6))

#These are called type hints.
# n: int means we expect n to be an integer.
# -> int means we expect the function to return an integer.
# They don't automatically enforce types at runtime.