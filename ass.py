dummy = "Hello world!"
print(dummy)

print(type(dummy))

num = 3
another_num = 3.0
print(type(num))
print(type(another_num))
val = True
print(type(val))
# Let's just print the actual values 

print(num)
print(another_num)
print(val)
num1 = 3
num2 = 5
print(num1, num2)
print(type(num1), type(num2))
# You can carry out addition simply by +

res = num1 + num2
print(res)



print(num1-num2)
print(num1*num2)
print(num2 / num1)   
print(num2 // num1)  
print(num2 % num1)   
# Let's cross check data type of division

print(type(num2/num1))
# Just like integer, arithmatic operations can be applied on float

new1 = 2.1
new2 = 0.3

print(new1 + new2)
print(new1 - new2)
# Float and integer can be added to each other

fir = 3
sec = 0.1
print (fir + sec)
# Float and integer can be added to each other

# Let's accept input from user
# input is a special function that allows user to type (and pass) user's own input

name = input('enter your name: ')   # once this is run, type anything in the box
print(name)
print(type(name))

# Now let's do some string operations on the passed string

text = input('Enter some text    ->')    # Pass any text
print(text.upper())
print(text.title())
print(text.find('e'))
print(text.count('e'))
print(text.replace('e','z'))
print(len(text))


# Let's first define two numbers in a variable and print them and their type

num1 = 3
num2 = 5
print(num1, num2)
print(type(num1), type(num2))

# You can carry out basic + - * /

print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num2 / num1)   # division sometimes may result in float

# Other arithmatic operators - // % **


print(num2 // num1)  # this is called floor division i.e. the output is quotient without reminder i.e. discarding the numbers after decimal point
print(num2 % num1)   # this is called modulus i.e. the reminder after division
print(3 ** 2)        # exponent (^) ---> 3^2

# Some more examples of floor division 

print(9 // 3)
print(8 // 3)
print(7 // 3)
print(6 // 3)

# Some more examples of modulus

print(9 % 3)
print(8 % 3)
print(7 % 3)
print(6 % 3)

# Python supports BODMAS rule when multiple operators are in line

print(5 * 4 + 1)          
print(1 + 5 * 4)  
print(5 * (4 + 1) )    



print(2 == 2)   
print(2 == 1)   


print(3 != 2)
 
print(3 > 2)
print(3 < 2)
 
print(3 >= 3)
print(3 >= 2)
 
print(3 <= 2)
 

num = 4
print(num)

num += 1   
print(num) 


num = 4
print(num)

num -= 1   
print(num) 
num = 4
num *= 2
print(num)

num = 4
num /= 2
print(num)



courses = ['be', 'bcom', 'bsc', 'mba', 'mcom', 'mbbs']
print(courses)   


print(type(courses))         


print(courses[0])
 

print(courses[2])

print(courses[0:2])

print(courses[1:5])  

print(courses[-1])  


print(courses[-1])   # -1 represents last


help(list)      

help(list.append)
# this is the same as above
help(courses.append)  
# Let's use append to append an element to our list.

courses.append('BE')
print(courses)
# To insert an element somewhere in the middle, say 3rd index

courses.insert(3, 'ME')           # i.e. insert requires position and value
print(courses)

# You can append another variable as well

c = 'B.Pharm'
courses.append(c)
print(courses)

# You can append a list within a list

new = ['11th', '12th']  
courses.append(new)     
print(courses)          
print(courses[-1])
# Note, in the above example, the list got inserted as a list only and not as individual items. 
# To add individual list items to the original list, use the function extend

help(courses.extend)
# The last 4 words are important in above definition - ELEMENTS FROM THE ITERABLE. ITERABLE in this case is thew new list that we are passing (see the first argument being passed to the function definiion)
# In other words, extend actually unpacks the other list and adds items to the original list instead of creating a nested list by simply inserting one list into the other

# Let's check
courses.extend(new)
print(courses)

# To remove last entry of list, use pop()

courses.pop()
print(courses)
# To remove specific item, use remove()

courses.remove('ba')
print(courses)    

# To sort a list, use sort()

courses.sort()         # this should give error, read below. you can comment it if you don't want to see the red mark
print(courses)



fruits = ['mango', 'apple', 'orange', 'kiwi', 'pineapple', 'papaya']
print(fruits)
fruits.sort()
print(fruits)

fruits.reverse()
print(fruits)

# Similary, sort works on the list with only numbers as well

nums = [12, 4, 2, 11, 1, 100]
print(nums)
nums.sort()
print(nums)
# to check length of list, use len()

countries = ['Russia', 'India', 'US', 'Japan', 'Germany', 'Italy', 'Zambia']
print(len(countries))
# Note that len() function is not only used for list. It can be used for string as well.

print(len('HELLO'))
nums = [8, 4, 2, 1, 16]     # Returns the highest number, when list is of numbers
print(max(nums))
print(min(nums))
print(sum(nums))
print(max(countries))   # Returns the one with highest alphabet, when list is made of strings
print(min(countries))
countries = ['Russia', 'India', 'US', 'Japan', 'Germany', 'Italy', 'Zambia']
# Let's define a simple for loop

for item in countries:            # item could be changed by any other random name. 
  print(item)

for x in countries:             # x can be changed to any other word
  print(x)

# Note that : is required at the end of for line. Also, the next code block needs to have 4 indentation (i.e. blank space). 
# Check the difference between these two examples

for x in countries:
  print(x)
print('Now I am outside the for loop')

print('-------------')

for x in countries:
  print(x)
  print('Now I am inside the for loop')
# Let's spice up the things little bit

for item in countries:
  print(item, len(item))          
for item in countries:
   print(f'{item} --- {item.upper()} --- {len(item)}')  
# Use enumerate() function to get index of element.

for id, item in enumerate(countries):   # enumerate returns index along with the actual item, hence we need to catch it explicitly. 
  print(id, item)
  # let's try to create a list using for loop and append()

cubes = []    # first define a blank list
for i in range(5):       # you can explore what range(5) gives. In short, it returns numbers upto 5. 
  cubes.append(i ** 3)
print(cubes)
# To deconstruct what is exactly happening in the above code, you can use print() like this

cubes = []    
for i in range(5):       
  print("i = ", i)
  cubes.append(i ** 3)
  print("Number appended (i ** 3) = ", i ** 3)
  print("Current status of cubes list = ", cubes)
print()
print('Outside for loop')
print(cubes)


fruits = [['mango','apple','pineapple'], ['sitafal', 'orange']]
print(fruits)
print(len(fruits))
print(fruits[0])
print(fruits[1])
print(fruits[0], type(fruits[0]))
print(fruits[1], type(fruits[1]))
print(fruits[0][0])
print(fruits[1][0])


### DIctionary

# Simple example

company = {
  "name": "Tesla",              # this is called dictionary iteam. This dictionary has 3 items. 
  "founder": 'Elon Musk',
  "established": 2003
}
print(company)
# To access specific dictionary iteam, call it using its key 

print(company['name'])

# Add new item in dictioary

company['location'] = 'US'
print(company)
# dict supports lot of functions

help(dict)
# Another way to get item

print(company.get('name'))    
print(company.get('namee'))  
# keys() and values() functions gives us all the keys and  values

print(company.keys())
print(company.values())

# Let's add new key value pair to dictioary and see if we get the updated list with .key()

company['newkey'] = 'newval'
print(company.keys())
print(company.values())
# TO delete an item, use pop

student = {
    'name' : 'John',
    'age' : 12,
    'class' : 7
}

print(student)

student.pop('class')   
print(student)
# del can also be used to delete an item

student = {
    'name' : 'John',
    'age' : 12,
    'class' : 7
}

print(student)

del student['class']    
print(student)
# Let's first define dictionary in a different way

new = dict({'name': 'Apple', 'year': 1975, 'founder': 'Steve Jobs and Steve Wozniak'})     # dict is special keyword, wrap your dictionary within dict() 

print(new)
print(type(new))
# simple for loop
for item in new:                                
   print(item)
# simple for loop
for item in new:             
  print(item, new[item])     


company = {
    'name': 'Apple',
    'year': 1975,
    'founders': {
        'first': 'Steve Jobs',
        'second': 'Steve Wozniak'
    }
    }
print(company)
print(company['founders'])
for item, val in company.items():
  print(item, val)
  print(type(company['founders']))

## Functions

# Let's define simple function

def hello():                    
    print('hello world')
# Let's call the function twice

hello()
hello()
# Let's pass some argument to the function

def hello (name):
  print(f'hello {name}')    # Note, the function body is limibted by indentetation. As long as it is there, it's a part of function body. 

hello('John')
hello(12)

print(type(hello))  
# Let's define a function that can carry out addition

def addthis(first, second):
  print(first + second)

addthis(12, 13)           
def hello_you(name):
    return (f'hello {name.upper()}')
print(hello_you('Students'))
def hi(name):    
    message = "Hi "+name  
    return message  

name = input("Enter the name:")    
print(hi(name))
def add():  
    a = 40  
    b = 30  
    c = a+b  
    return c  

print("The sum is:", add())
def add(a,b):  
    return a+b; 

a = int(input("Enter a: "))  
b = int(input("Enter b: "))    
    
print("Sum = ",add(a,b)) 
p = int(input("Enter the principle amount? "))    
r = float(input("Enter the rate of interest? "))     # sometimes interest rate could be in fraction like 8.5 or something, so float
t = int(input("Enter the time in years? "))

def simple_interest(p,t,r):    
    return (p*t*r)/100    

  
print("Simple Interest: ",simple_interest(p,r,t))   
# For readability, you can call function by writing the name of arguments

def find_distance(speed, time):        
    print(speed, time)
    return speed * time
d = find_distance(speed=10, time=3)   
d = find_distance(time=3, speed=10)     
print(d)

d = find_distance(3,10)  
print(d)



## IF ELSE

# An "if statement" is written by using the if keyword, followed by condition and then :

a = 33
b = 200
if b > a:
  print("b is greater than a")
# Python relies on indentation (whitespace at the beginning of a line) to define scope in the code.
# If statement, without indentation (will raise an error)

a = 33
b = 200
if b > a:
    print("b is greater than a") # you will get an error    # this line will give error. Give a tab or 4 spaces and run again. 
# We can find the number is even or odd.

n = int(input(" Enter a number to check:"))

if n % 2 == 0:
  print("It's an even number.")
if n % 2 != 0:
  print("It's an odd number.")
if n == 0:
  print("The number is neither even nor odd. Rather you entered Zero.")
# Using If statement, we can find largest number among the

a = int(input("Enter the Value of a: "));  
b = int(input("Enter the Value of b: "));  
c = int(input("Enter the Value of c: "));  

if a>b and a>c:  
    print("a is largest input.");  
if b>a and b>c:  
    print("b is largest input.");  
if c>a and c>b:  
    print("c is largest input.");  
# The else keyword catches anything which isn't caught by the preceding conditions.
# If the condition provided in the if statement is false, then the else statement will be executed.


a = 200
b = 33
if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")
  age = int (input("Enter your age? "))  
if age>=18:  
    print("You are eligible to vote !!")  
else:  
    print("Sorry! you have to wait !!")

## For Loop

# Use for loop to iterate through a list
courses = ['ba', 'bcom', 'bsc', 'be']

for course in courses:
    print(course)
# Use for loop to iterate through a tuple
fuits = ('apple', 'banana', 'mango')

for fruit in fruits:
    print(fruit)

# Use for loop to iterate through a dictionary
company = {'name': 'Tesla', 'founder':'Elon', 'year': 2003}

for item in company:
    print(item, company[item])
# Use for loop to iterate through a string
text = 'Hello'
for i in text:
  print(i)

# range() comes handy when using for loop

for i in range(5):   # prints from 0 to 4
  print(i)

print('------------')

for i in range(3,8):   # prints from 3 to 7
  print(i)
  # Use enumerator for getting index

courses = ['ba', 'bcom', 'bsc', 'be']
for id, item in enumerate(courses):
  print(id, item)

# If you want index, but don't want to use enumerate, there is another way

courses = ['ba', 'bcom', 'bsc', 'be']

for i in range(len(courses)):               

  print(i, courses[i])
# we can use condition inside for loop
courses = ['ba', 'bcom', 'bsc', 'be']

for course in courses:
    if course == 'bcom':
        print(course)
    else:
        print('Course is NOT bcom')
# if item is 'bsc', stop the current iteration but continue with the next

courses = ['ba', 'bcom', 'bsc', 'be']
for course in courses:
  if course == 'bsc':
    continue
  print(course)

# Let's write a function that calculates square of each number
num = [1, 2, 3, 4, 5, 6, 7]

def sqr(item):
  return item * item

for i in num:
  print(i, sqr(i))

# This gives the sum of the given list.

num = [10,30,23,43,65,12]  
sum = 0  
for i in num:  
    sum = sum + i     # or we can write sum += i
print("The sum is:",sum)  
# This gives multiplication table of number n given by user input

num = int(input("Enter the number "))  
for i in range(1,11):  
    c = num * i  
    print(f"{num} x {i} ====> {c}") 
# For loop inside for loop

adj = ["red", "big", "tasty"] #outer loop  
fruits = ["apple", "banana", "cherry"] #inner loop 

for x in adj:
  for y in fruits:
    print(x, y)



# NESTED loop

for i in range(4): # outer loop
    for j in range(20, 24): # inner loop
        print(i, j)
# Prints a pattern using astrisk symbol

rows = int(input("Enter the rows  :"))  
for i in range(0, rows+1):             
    for j in range(i):                  
        print("*", end='')        
    print()                               

# If letter is 'c' then say 'Found letter' else print the letter

letters = ['a', 'b', 'c', 'd', 'e']
for letter in letters:
    if letter == 'c':
        print('Found letter')
        break
    else:
        print(letter)

## While Loop


x = 1
while x < 5:       
   print(x)
x += 1     

# To keep running while loop forever, use while True
# The following program will keep asking you for input,, until you write stop

while True:
    name = input('Input name: ')
    if name == 'stop':
        break
    print("Your name is:", name)

# When you encouter the letter 't', stop. Till then continue.
i = 0  
str1 = 'Beautiful'  
  
while i < len(str1):   
    if str1[i] == 't':   
        i += 1  
        break  
    print('Current Letter :', str1[i])   
    i += 1 

## Class and Object
class Employee:            
    name = "John"          

emp = Employee()           
type(emp)                 
# Object of a class can access attributes of the class

print(emp.name)    
print(emp.age)
# Let's define one method 
# Method is also part of class, so it should have the indentation as well

class Employee:            
    name = "Sana"          
    age = 26

    def hello(self):         
      print("Hello")

emp = Employee()           
emp.hello()      
# The above code is correct, but we'd like to pass name and age when we create object. 
# So this is how we'll modify the code

class Employee:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    
    def details(self):
        print("Employee Name: ",  self.name)
        print("Employee Age: ", self.age)
 

emp1 = Employee("John", 26)  
emp2 = Employee("Jane", 24)      

emp1.details()
emp2.details()


### What is a Module

### Math Module
import math


help(math)
math.sqrt(4)
# But if you import sqrt() specifically, then you can access it just like that. 
# e.g.

from math import sqrt       
sqrt(4)                     
# Continuing ahead

math.log10(100)
math.sqrt(60)
math.pi
# date module
from datetime import date
print(date.today())
today = date.today()
print(today)

