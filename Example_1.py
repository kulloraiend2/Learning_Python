b = [1, 2, 3]
b

def add_numbers(a, b):
    """
    Add two numbers together

    Returns
    -------
    the_sum : type of arguments
    """
    return a + b

add_numbers(1, 2)
help(add_numbers)

for x in array:
  if x < pivot:
    less.append(x)
  else:
    greater.append(x)

def isiterable(obj):
  try:
    iter(obj)
    return True
  except TypeError: # not iterable
    return False
  
isiterable([1, 2, 3])
isiterable((1, 2, 3))
isiterable("a string")
isiterable("a")

a_list = ["foo", 2, [4, 5]]
a_list[1] = (1,2)
a_list
a_list[2] = (3,7)
a_list

a_tuple = (3, 5, (4, 5))
a_tuple
a_tuple[1] = 1

s = "3.14159"
float(s)

1 + None

x = 5
print(x)
type(x)

def decorator(func):
    def wrapper():
        print("Before calling the function.")
        func()
        print("After calling the function.")
    return wrapper

@decorator # Applying the decorator to a function
def greet():
    print("Hello, World!")
greet()

greet = decorator(greet)
greet()
