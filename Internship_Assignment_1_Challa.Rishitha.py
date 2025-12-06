#!/usr/bin/env python
# coding: utf-8

# # Internship_Assignment_1

# ## 1. Here is a sample line of code that can be executed in Python:
# 
#     print("Hello, World!")
#     You can just as easily store a string as a variable and then print it to stdout:
#     
#     my_string = "Hello, World!"
#     print(my_string)
#     The above code will print Hello, World! on your screen. Try it yourself in the editor below!
#     
#     Input Format
#     
#     You do not need to read any input in this challenge.
#     
#     Output Format
#     
#     Print Hello, World! to stdout.
#     
#     Sample Output 0
#     
#     Hello, World!

# In[1]:


if __name__ == '__main__':
    my_string = "Hello, World!"
    print(my_string)


# ## 2.Given an integer, n, perform the following conditional actions:
#     . If n is odd, print Weird
#     
#     . If n is even and in the inclusive range of 2 to 5, print Not Weird
#     . If n is even and in the inclusive range of 6 to 20, print Weird
#     . If n is even and greater than 20, print Not Weird
#     
#     Input Format
#     
#     A single line containing a positive integer, n.
#     
#     Constraints
#     
#     . 1 < n ≤ 100
#     
#     Output Format
#     
#     Print Weird if the number is weird. Otherwise, print Not Weird.
#     
#     Sample Input O
# 
#     3
#     Sample Input O
#     
#     3
#     
#     Sample Output O
#     
#     Weird
#     
#     Explanation O
#     
#     n=3
#     
#     n is odd and odd numbers are weird, so print Weird.
#     
#     Sample Input 1
#     
#     24
#     
#     Sample Output 1
#     
#     Not Weird
# 
#     Explanation 1
#     
#     n=24
#     
#     n > 20 and n is even, so it is not weird.

# In[2]:


import math
import os
import random
import re
import sys



if __name__ == '__main__':
    n = int(input().strip())
    if n%2!= 0 or 6<=n<=20:
        print("Weird")
    else:
        print("Not Weird")


# ## 3. The provided code stub reads two integers from STDIN, a and b. Add code to print three
#     
#     lines where:
#     
#     1. The first line contains the sum of the two numbers.
#     
#     2. The second line contains the difference of the two numbers (first - second).
#     
#     3. The third line contains the product of the two numbers.
#     
#     Example
#     
#     a= 3
#     
#     b=5
#     
#     Print the following:
#     
#     8
#     
#     -2
#     
#     15
# 

# In[3]:


if __name__ == '__main__':
    a = int(input())
    b = int(input())
    add =a+b
    sub =a-b
    mul = a*b
    print(add)
    print(sub)
    print(mul)


# ## 4. The provided code stub reads two integers, a and b, from STDIN.
# 
#     Add logic to print two lines. The first line should contain the result of integer division, a //
#     b. The second line should contain the result of float division, a / b.
#     
#     No rounding or formatting is necessary.
#     
#     Example
#     
#     a= 3
#     
#     b=5
#     
#     . The result of the integer division 3//5 = 0.
#     . The result of the float division is 3/5 = 0.6.
#     
#     Print:
#     0
#     0.6

# In[5]:


if __name__ == '__main__':
    a = int(input())
    b = int(input())
    print(a//b)
    print(a/b)


# ## 5.The provided code stub reads an integer, n, from STDIN. For all non-negative integers
#     i < n, print i2.
#     
#     Example
#     n=3
#     
#     The list of non-negative integers that are less than n = 3 is [0, 1, 2]. Print the square of
#     each number on a separate line.
#     output:
#     0
#     1
#     4

# In[7]:


if __name__ == '__main__':
    n = int(input())
    for i in range(n):
        print(i**2)


# ## 6. Given a year, determine whether it is a leap year. If it is a leap year, return the Boolean
#     True, otherwise return False.
#     
#     Note that the code stub provided reads from STDIN and passes arguments to the
#     is_leap function. It is only necessary to complete the is_leap function.

# In[8]:


def is_leap(year):
    leap = False
    
    # Write your logic here
    if (year%4==0 and year%100 != 0) or (year%400 ==0):
        return True
    else:
        return leap

year = int(input())
print(is_leap(year))


# ## 7.The included code stub will read an integer, n, from STDIN.
# 
#     Without using any string methods, try to print the following:
#     
#     123 ... n
#     
#     Note that " ... " represents the consecutive values in between.
#     
#     Example
#     
#     n=5
#     
#     Print the string 12345.
#     
#     Input Format
#     
#     The first line contains an integer n.
#     
#     Constraints
#     
#     1≤n≤150
#     
#     Output Format
#     
#     Print the list of integers from 1 through n as a string, without spaces.

# In[10]:


if __name__ == '__main__':
    n = int(input())
    s = ''
    for i in range(1,n+1):
        s=s+str(i)
print(s)

