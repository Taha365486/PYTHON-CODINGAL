def factorial(n):
    '''This is a recurive function to find the factorial of a numeber'''
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
print("The fatorial of 10 is", factorial(10))