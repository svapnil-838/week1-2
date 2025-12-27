#Q1
'''
a = int(input("enter a intager")) #declared the intager as a input
b = float(input("enter a string")) #declared the float too
#double type don't exist in python i assume
print("this is a intager=",a)
print("this is a string=",b) #printed the values
'''


#Q2
import math #pls don't comment it out or no code will run 
'''
c = float(input("enter value to find it's diff values"))
print("this is cealing value = ", math.ceil(c))
print("this is floor value = ", math.floor(c))
print("this is absolute value = ", math.fabs(c))



#Q3

RPM = float(input("enter RPM"))
POWER= float(input("enter power"))
SST = float(input("enter safe sheer stress"))
TENSION = (POWER*60)/(2*math.pi*RPM)
DIAMETER = math.cbrt((16*TENSION)/(math.pi*SST))
print("The safe diameter is = ", DIAMETER, "m")



#Q4

x = float(input("enter x coordinates"))
y = float(input("enter y coordinates"))
z = float(input("enter z coordinates"))

#for  polar coordinates 
r = math.sqrt(x**2 + y**2)
theta = math.atan(y/x)
print("the r = ", r)
print("the theta in degree = ", math.degrees(theta))
print("the theta in radian = ", math.radians(theta))
print("the polar coordinates are (",r,",",math.radians(theta),")")

#for spherical coordinates 
Distance = math.sqrt(x**2 + y**2 + z**2)
#theta is gonna be same
phai = math.acos(z/Distance)
print("the distance = ", Distance) 
print("the phai in degree = ", math.degrees(phai))
print("the phai in radians = ", math.radians(phai))
print("the spherical coodinates = (", Distance, ",", math.radians(theta),",", math.radians(phai), ")")



#Q5
value4itssqrt = float(input("enter a value to find its sqareroot"))
print("squareroot of the number is = ", math.sqrt(value4itssqrt))

base = float(input("enter  the base = "))
powerofnum = float(input("enter the power = "))
print("base^power = ", math.pow(base,powerofnum))

Nlogvalue = float(input("enter the value to find its Nlog"))
print("natural-log value is = ", math.log(Nlogvalue))

angle = float(input("enter the angle in degree to find its sin,cos and tan"))
print("the sin value is = ", math.sin(math.radians(angle)))
print("the cos value is = ", math.cos(math.radians(angle)))
print("the tan value is = ", math.tan(math.radians(angle)))

angle4hyperbolic = float(input("enter the angle  in degrees to find hyperbolic sin,cos and tan"))
print("the hyperbolic sin value is = ", math.sinh(math.radians(angle4hyperbolic))) 
print("the hyperbolic cos value is = ", math.cosh(math.radians(angle4hyperbolic)))
print("the hyperbolic tan value is = ", math.tanh(math.radians(angle4hyperbolic)))



#Q6
e = float(input("enter the float value to find its rounfed value"))
g = int(input("enter the decimal places to round off"))
print("the rounded value is = ", f"{e:.{g}f}")
'''


