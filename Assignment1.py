# Given two numbers, find the larger one.
# input- 5 and 6, output- 6
a = 5
b = 6

if a > b:
    print("largest number is: ", a)
    
else:
    print("largest number is: ", b)
               
    
# Given a number n, print all numbers from 1 to n.
# input- 5, output- 1 2 3 4 5 
n = 5

for i in range(1, n + 1):
    print(i)
    
    
# Determine if the input number is positive, negative or zero. 
# input- -3, output- the number is negative.
num = -3

if num > 0:
    print("positive number")
    
elif num < 0:
    print("negative number")
    
else:
    print("zero")
    
    
# Given a number, find the sum of its dight. 
# input- 123, output- 6
num = 123

sum = 0

while num > 0:
    dight = num % 10
    sum += dight
    num = num // 10
print("sum of dights is: ", sum)


#  calculate the factorial of a given number. input- 4, output- 24
# input- 4, output- 24
num = 4

facto = 1
total = 0

for i in range(1, num + 1):
    facto *= i
print("factorial of nums is: ", facto)


# count how many times a specific dight appears max in a number.
# input 1233321, output 3
n = 1233321
n_str = str(n)
max_count = 0

for dight in str(n):
    count = str(n).count(dight)
    if count > max_count:
       max_count = count 
       
print(max_count)


# find the greatest common divisor(GCd) of two numbers.
# input 8 and 12, output 4

a = 8
b = 12

GCD = 1

for i in range(1, min(a,b) + 1):
    if a % i == 0 and b % i == 0:
        GCD = i
print("GCD is: ", GCD)


# Reverse the given string
# input "aiquest", output "tseuqia"

text = "aiquest"
reverse = ""

for i in range(len(text)-1, -1, -1):
    reverse += text[i]
print(reverse)


# check if a number is an Armstrong number (the sum of its dights raised to the power of the number of dights equals the number)
# input 153, output 153 is an Armstrong number
num = 153
temp = num
power = len(str(num))
total = 0

while temp > 0:
    dight = temp % 10
    total += dight ** power
    temp = temp // 10
    
if total == num:
    print("153 is armstrong number")
    
else:
    print("not an armstrong number")
    
    


