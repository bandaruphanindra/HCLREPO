def factorial(n):
    if n<=1:
        return n
    else:
        return n*factorial(n-1)
n=int(input("enter n"))
result=factorial(n)
print(result)