#define a function to calculate cube
def cube(number):
    return number*number*number

#defining a func which will execute cube func only when the user entered number is divisible by 3.

def by_three(number):
    if number%3==0:
        return cube(number)
    else:
        return False
    
print(by_three(9)) #9 div by 3 
print(by_three(4))
