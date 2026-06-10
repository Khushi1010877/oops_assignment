
# 1. Explain the importance of Functions

"""
Functions are reusable blocks of code that improve modularity, reduce repetition,
enhance readability, and allow easier debugging. They enable code reuse,
abstraction, and testing.
"""

# 2. Write a basic function to greet students

def greet_students():
    print("Hello, students!")

greet_students()  # Example call


# 3. Difference between print and return statements

"""
print() outputs a value to the console but does not return anything (None).
return sends a value back to the caller and exits the function.
"""

def example_print():
    x = 10
    print(x)  # Displays 10, but the function returns None

def example_return():
    x = 10
    return x  # The function returns 10


# 4. What are *args and **kwargs
"""
*args allows a function to accept any number of positional arguments (tuple).
**kwargs allows any number of keyword arguments (dictionary).
"""

def demo_args_kwargs(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)

demo_args_kwargs(1, 2, 3, name="Alice", age=25)


# 5. Explain the iterator function

"""
An iterator is an object that implements __iter__() and __next__() methods.
It produces a sequence of values one at a time. The built-in iter() function
creates an iterator from an iterable.
"""

# Example
my_list = [1, 2, 3]
it = iter(my_list)
print(next(it))  # 1


# 6. Generate squares of numbers from 1 to n using a generator

def squares_generator(n):
    for i in range(1, n+1):
        yield i*i

print(list(squares_generator(5)))  # [1, 4, 9, 16, 25]

# 7. Generate palindromic numbers up to n using a generator

def palindromic_numbers(n):
    for num in range(1, n+1):
        if str(num) == str(num)[::-1]:
            yield num

print(list(palindromic_numbers(100)))  # [1,2,...,99]


# 8. Generate even numbers from 2 to n using a generator

def even_numbers(n):
    for i in range(2, n+1, 2):
        yield i

print(list(even_numbers(10)))  # [2,4,6,8,10]


# 9. Generate powers of two up to n using a generator

def powers_of_two(n):
    power = 1
    while power <= n:
        yield power
        power *= 2

print(list(powers_of_two(50)))  # [1,2,4,8,16,32]


# 10. Generate prime numbers up to n using a generator

def primes_up_to(n):
    for num in range(2, n+1):
        for i in range(2, int(num**0.5)+1):
            if num % i == 0:
                break
        else:
            yield num

print(list(primes_up_to(20)))  # [2,3,5,7,11,13,17,19]

# 11. Lambda function to calculate sum of two numbers

sum_lambda = lambda a, b: a + b
print(sum_lambda(3, 5))  # 8

# 12. Lambda function to calculate square of a number

square_lambda = lambda x: x * x
print(square_lambda(4))  # 16


# 13. Lambda function to check even or odd

even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"
print(even_odd(7))  # Odd


# 14. Lambda function to concatenate two strings

concat = lambda s1, s2: s1 + s2
print(concat("Hello, ", "World!"))  # Hello, World!


# 15. Lambda function to find maximum of three numbers

max_of_three = lambda a, b, c: max(a, b, c)
print(max_of_three(10, 25, 15))  


# 16. Generate squares of even numbers from a given list

numbers = [1, 2, 3, 4, 5, 6]
squares_of_evens = [x**2 for x in numbers if x % 2 == 0]
print(squares_of_evens)  # [4, 16, 36]


# 17. Calculate product of positive numbers from a list

from functools import reduce
numbers = [2, -3, 4, 5, -1]
product = reduce(lambda x, y: x*y, (n for n in numbers if n > 0), 1)
print(product)  # 40 (2*4*5)


# 18. Double the values of odd numbers from a list

numbers = [1, 2, 3, 4, 5]
doubled_odds = [x*2 for x in numbers if x % 2 != 0]
print(doubled_odds)  # [2, 6, 10]


# 19. Calculate sum of cubes of numbers from a list

numbers = [1, 2, 3, 4]
sum_cubes = sum(x**3 for x in numbers)
print(sum_cubes)  # 1+8+27+64 = 100


# 20. Filter out prime numbers from a given list

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
primes = list(filter(is_prime, numbers))
print(primes)  # [2,3,5,7]

# 22. Lambda function to calculate sum of two numbers

sum_lambda = lambda a, b: a + b
print(sum_lambda(3, 5))  # 8

# 23. Lambda function to calculate square of a number

square_lambda = lambda x: x * x
print(square_lambda(4))  # 16


# 24. Lambda function to check even or odd

even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"
print(even_odd(7))  # Odd


# 25. Lambda function to concatenate two strings

concat = lambda s1, s2: s1 + s2
print(concat("Hello, ", "World!"))  # Hello, World!


# 26. Lambda function to find maximum of three numbers

max_of_three = lambda a, b, c: max(a, b, c)
print(max_of_three(10, 25, 15))  


# 27. What is encapsulation in OOP?

"""
Encapsulation bundles data (attributes) and methods into a single unit (class)
and restricts direct access to some components. It protects internal state
and enforces controlled access via methods.
"""


# 28. Explain the use of access modifiers in Python classes

"""
Python uses naming conventions:
- Public: name
- Protected: _name (intended for internal use)
- Private: __name (name mangling to avoid accidental override)
"""
class Example:
    def __init__(self):
        self.public = 1
        self._protected = 2
        self.__private = 3


# 29. What is inheritance in OOP?

"""
Inheritance allows a class (child) to acquire attributes and methods from
another class (parent). It promotes code reuse and establishes a hierarchy.
"""

# 30. Define polymorphism in OOP

"""
Polymorphism means "many forms". It allows objects of different classes to
respond to the same method call in their own way.
"""


# 31. Explain method overriding in Python

"""
Method overriding occurs when a child class provides a specific implementation
of a method already defined in its parent class.
"""


# 32. Parent Animal with make_sound, child Dog overriding to "Woof!"

class Animal:
    def make_sound(self):
        print("Generic animal sound")

class Dog(Animal):
    def make_sound(self):
        print("Woof!")

animal = Animal()
dog = Dog()
animal.make_sound()
dog.make_sound()


# 33. Override move method in Dog to print "Dog runs"

class Animal:
    def move(self):
        print("Animal moves")

class Dog(Animal):
    def move(self):
        print("Dog runs")

dog = Dog()
dog.move()


# 34. Multiple inheritance: DogMammal from Dog and Mammal

class Mammal:
    def reproduce(self):
        print("Giving birth to live young.")

class Dog:
    def make_sound(self):
        print("Woof!")

class DogMammal(Dog, Mammal):
    pass

dm = DogMammal()
dm.make_sound()
dm.reproduce()


# 35. GermanShepherd overriding make_sound to "Bark!"

class GermanShepherd(Dog):
    def make_sound(self):
        print("Bark!")

gs = GermanShepherd()
gs.make_sound()


# 36. Constructors in Animal and Dog with different params

class Animal:
    def __init__(self, species):
        self.species = species
        print(f"Animal created: {species}")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__("Canine")
        self.name = name
        self.breed = breed
        print(f"Dog: {name}, {breed}")

dog = Dog("Buddy", "Golden Retriever")


# 37. What is abstraction in Python? How is it implemented?

"""
Abstraction hides implementation details and shows only essential features.
In Python, it is implemented using abstract base classes (ABC) and
@abstractmethod decorator from abc module.
"""
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


# 38. Importance of abstraction in OOP

"""
Abstraction reduces complexity, improves code maintainability, allows
focus on what an object does instead of how, and enforces a contract for
subclasses.
"""


# 39. Difference between abstract methods and regular methods

"""
Abstract methods are declared but contain no implementation; they must be
overridden by subclasses. Regular methods have an implementation and may
be optionally overridden.
"""


# 40. Achieving abstraction using interfaces in Python

"""
Python does not have explicit interfaces, but abstract classes with only
abstract methods act as interfaces. Additionally, protocols (duck typing)
can serve as implicit interfaces.
"""
class Drawable(ABC):
    @abstractmethod
    def draw(self):
        pass


# 41. Common interface for related classes using abstraction

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(Payment):
    def pay(self, amount):
        print(f"Paid {amount} via credit card")

class PayPal(Payment):
    def pay(self, amount):
        print(f"Paid {amount} via PayPal")

# 42. Polymorphism through method overriding

"""
Python achieves polymorphism by allowing subclasses to override methods.
When a method is called on a base class reference that points to a derived
object, the overridden method executes.
"""


# 43. Base class with method and subclass overriding it

class Base:
    def show(self):
        print("Base")

class Derived(Base):
    def show(self):
        print("Derived")


# 44. Base class and multiple subclasses with overridden methods

class Bird:
    def fly(self):
        print("Bird flies")

class Sparrow(Bird):
    def fly(self):
        print("Sparrow flits")

class Eagle(Bird):
    def fly(self):
        print("Eagle soars")

# =============================================================================
# 45. How polymorphism improves code readability and reusability
# =============================================================================
"""
Polymorphism allows writing generic code that works on a base class/interface.
This reduces duplication (reusability) and makes code easier to understand
(readability) because you can call the same method on different objects.
"""

# =============================================================================
# 46. Polymorphism with duck typing in Python
# =============================================================================
"""
Duck typing: "If it walks like a duck and quacks like a duck, it's a duck."
Python does not enforce types; any object that provides the required method
can be used. Example:
"""
class Duck:
    def sound(self):
        print("Quack")
class Person:
    def sound(self):
        print("I can quack like a duck")
def make_sound(obj):
    obj.sound()
make_sound(Duck())
make_sound(Person())

# =============================================================================
# 47. How to achieve encapsulation in Python
# =============================================================================
"""
Encapsulation is achieved by using private (__) and protected (_) attributes
and providing public getter/setter methods or properties.
"""

# =============================================================================
# 48. Can encapsulation be bypassed in Python? If so, how?
# =============================================================================
"""
Yes, name mangling for private attributes can be bypassed using _ClassName__attr.
Protected attributes are accessible directly by name. Encapsulation is
convention-based, not enforced.
"""

# =============================================================================
# 49. BankAccount with private balance and methods
# =============================================================================
class BankAccount:
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        else:
            print("Insufficient funds or invalid amount")

    def check_balance(self):
        return self.__balance

acc = BankAccount(100)
acc.deposit(50)
acc.withdraw(30)
print(acc.check_balance())

# =============================================================================
# 50. Person class with private name/email and getter/setter for email
# =============================================================================
class Person:
    def __init__(self, name, email):
        self.__name = name
        self.__email = email

    def get_email(self):
        return self.__email

    def set_email(self, new_email):
        if "@" in new_email:
            self.__email = new_email
        else:
            print("Invalid email")

p = Person("Alice", "alice@example.com")
print(p.get_email())
p.set_email("new@example.com")
print(p.get_email())

# =============================================================================
# 51. Why encapsulation is a pillar of OOP?
# =============================================================================
"""
Encapsulation protects internal state, prevents unintended interference,
and allows the class to change internal implementation without affecting
external code, promoting maintainability and modularity.
"""

# =============================================================================
# 52. Decorator that prints message before and after function execution
# =============================================================================
def simple_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@simple_decorator
def say_hello():
    print("Hello!")

say_hello()

# =============================================================================
# 53. Decorator accepting arguments and printing function name
# =============================================================================
def named_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Before calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"After calling {func.__name__}")
        return result
    return wrapper

@named_decorator
def add(a, b):
    return a + b

print(add(3, 4))

# =============================================================================
# 54. Two decorators applied in order
# =============================================================================
def decorator_A(func):
    def wrapper():
        print("A start")
        func()
        print("A end")
    return wrapper

def decorator_B(func):
    def wrapper():
        print("B start")
        func()
        print("B end")
    return wrapper

@decorator_A
@decorator_B
def hello():
    print("Hello World")

hello()  # Output order: A start, B start, Hello World, B end, A end

# =============================================================================
# 55. Decorator that accepts and passes function arguments
# =============================================================================
def pass_args_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Arguments: {args}, {kwargs}")
        return func(*args, **kwargs)
    return wrapper

@pass_args_decorator
def multiply(x, y):
    return x * y

print(multiply(5, 3))

# =============================================================================
# 56. Decorator that preserves metadata of the original function
# =============================================================================
from functools import wraps

def preserve_metadata(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        """Wrapper docstring"""
        return func(*args, **kwargs)
    return wrapper

@preserve_metadata
def example_func():
    """Original docstring"""
    pass

print(example_func.__name__)  # example_func
print(example_func.__doc__)   # Original docstring

# =============================================================================
# 57. Calculator class with static method add
# =============================================================================
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(10, 20))

# =============================================================================
# 58. Employee class with class method get_employee_count
# =============================================================================
class Employee:
    count = 0

    def __init__(self):
        Employee.count += 1

    @classmethod
    def get_employee_count(cls):
        return cls.count

e1 = Employee()
e2 = Employee()
print(Employee.get_employee_count())  # 2

# =============================================================================
# 59. StringFormatter with static method reverse_string
# =============================================================================
class StringFormatter:
    @staticmethod
    def reverse_string(s):
        return s[::-1]

print(StringFormatter.reverse_string("Python"))

# =============================================================================
# 60. Circle class method calculate_area
# =============================================================================
import math

class Circle:
    @classmethod
    def calculate_area(cls, radius):
        return math.pi * radius * radius

print(Circle.calculate_area(5))

# =============================================================================
# 61. TemperatureConverter static method celsius_to_fahrenheit
# =============================================================================
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(c):
        return (c * 9/5) + 32

print(TemperatureConverter.celsius_to_fahrenheit(25))  # 77.0

# =============================================================================
# 62. Purpose of __str__() method with example
# =============================================================================
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def __str__(self):
        return f"'{self.title}' by {self.author}"

book = Book("1984", "Orwell")
print(book)  # '1984' by Orwell

# =============================================================================
# 63. How __len__() works with example
# =============================================================================
class Playlist:
    def __init__(self, songs):
        self.songs = songs
    def __len__(self):
        return len(self.songs)

pl = Playlist(["Song1", "Song2"])
print(len(pl))  # 2

# =============================================================================
# 64. Usage of __add__() with example
# =============================================================================
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(1, 2)
v2 = Vector(3, 4)
print(v1 + v2)  # Vector(4, 6)

# =============================================================================
# 65. Purpose of __getitem__() with example
# =============================================================================
class MyList:
    def __init__(self, items):
        self.items = items
    def __getitem__(self, index):
        return self.items[index]

ml = MyList([10, 20, 30])
print(ml[1])  # 20

# =============================================================================
# 66. Usage of __iter__ and __next__ with iterator example
# =============================================================================
class CountDown:
    def __init__(self, start):
        self.current = start
    def __iter__(self):
        return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        val = self.current
        self.current -= 1
        return val

for num in CountDown(3):
    print(num)  # 3,2,1

# =============================================================================
# 67. Getter method using property decorator
# =============================================================================
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    @property
    def celsius(self):
        """Getter for celsius"""
        return self._celsius

t = Temperature(25)
print(t.celsius)  # 25

# =============================================================================
# 68. Setter method using property decorator
# =============================================================================
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    @property
    def celsius(self):
        return self._celsius
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero")
        self._celsius = value

t = Temperature(25)
t.celsius = 30
print(t.celsius)

# =============================================================================
# 69. Purpose of @property decorator with example
# =============================================================================
"""
@property allows you to define methods that can be accessed like attributes,
adding logic (validation, computation) without changing the interface.
"""
class Circle:
    def __init__(self, radius):
        self._radius = radius
    @property
    def area(self):
        return math.pi * self._radius ** 2

c = Circle(5)
print(c.area)  # computed property, not a method call

# =============================================================================
# 70. @deleter decorator example
# =============================================================================
class Data:
    def __init__(self, value):
        self._value = value
    @property
    def value(self):
        return self._value
    @value.deleter
    def value(self):
        print("Deleting value")
        del self._value

d = Data(42)
del d.value  # triggers deleter

# =============================================================================
# 71. Encapsulation relation with property decorators
# =============================================================================
"""
Property decorators provide controlled access to private attributes, enabling
encapsulation. They allow validation, logging, or computed values while
maintaining a clean attribute-like interface.
"""
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
    @property
    def balance(self):
        """Getter - read only"""
        return self.__balance
    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError("Balance cannot be negative")

acc = BankAccount(100)
print(acc.balance)   # getter
acc.balance = 200    # setter
# acc.balance = -5   # raises ValueError