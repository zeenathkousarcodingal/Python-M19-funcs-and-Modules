def factorial(x):
    if x==0 or x==1:
        return 1
    else:
        #calling  function inside a function
        return x*factorial(x-1)

print("the factorail of 0 is:",factorial(0))
print("the factorail of 1 is:",factorial(1))
print("the factorail of 2 is:",factorial(2))
print("the factorail of 3 is:",factorial(3))
print("the factorail of 4 is:",factorial(4))