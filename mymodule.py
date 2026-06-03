#Difference between module,library,package:

#MODULE: A module is a single python file it consists of python code. it typically consists of functions , classes, variables that can be used in other python scripts or programs.
      #examples of module include: math.py,random.py or mymodule.py

#PACKAGE: A package in python is a directory it containing one or more python modules and an __init__.py file.
#The init.py file can be empty or contain intilization code for the package
       #examples of package include:numpy,pandas,django

#Library: A library can consitof multiple of modules and packages,oraganised to serve a particular purpose or domain.
        #examples of libraries include: Requests,numpy,pandas and matplotlib.

#NOTE": Every python file is a module and import is a keyword and every file python file is saved internally with variable name as "__main__".


def greetings(name):
    print("Welcome",name)

'''a=4
b=7
c=a+b
print("the sum is",c)

d={"idnos":[10,20,30],
   "names":["mounika","Nidhi","ujwala"]
   "marks":[60,70,80]}'''

'''if __name__=="__main__":
    a=[10,20,30,40,50]
    a.append("code")
    a.extend("code")
    print(a)'''

'''def dummy():
    if __name__=="main__":
        print("this program is run as script")
    else:
        print("this program is run as module")
dummy()'''

'''import math
print(math.pi)
print(math.pi*5)
print(math.sqrt(2))
print(math.log(2))
print(math.tan(45))
print(math.sin(30))
print(math.cos(60))
print(math.pow(2,4))
print(math.ceil(5.8))
print(math.floor(2.9))'''

#sys module:
'''import sys
print(sys.path)

for i in sys.path:
    print(i)
print(sys.version)'''

#os module:
#os is a module which interacts directly with our system.
'''import os
print(os.path)
print(os.getcwd()) #cwd-correct working directory
print(os.listdir())
print(os.mkdir("june3"))'''















