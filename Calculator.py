from math import *
Multiplication = False
Subtraction = False
Addition = False
sqart = False
Division = False

print("Working problem solvers are, Add\"+\", subtract\"-\", multiply\"*\", Divide\"/\", Square root\"sqrt\"")
Number1 = input("Number 1: ")
ProblemType = input("Problem: ")
if ProblemType == "sqrt":sqart = True
if sqart == True:print(sqrt(float(Number1)))
else:Number2 = input("Number 2: ")

if ProblemType == "*":Multiplication = True
if ProblemType == "-":Subtraction = True
if ProblemType == "+":Addition = True
if ProblemType == "/":Division = True

if Multiplication == True:print(float(Number1)*float(Number2))
if Addition == True:print(float(Number1)+float(Number2))
if Subtraction == True:print(float(Number1)-float(Number2))
if Division == True:print(float(Number1)/float(Number2))