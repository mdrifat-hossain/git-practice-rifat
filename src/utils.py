def add(a,b):
    try:
        return a+b
    except TypeError:
        return "Invalid input for addition"

def substract(a,b):
    try:
        return a-b
    except TypeError:
        return "Invalid input for subtraction"

def multiply(a,b):
    try:
        return a*b
    except TypeError:
        return "Invalid input for multiplication"

def division(a,b):
    try: 
        return a/b
    except ZeroDivisionError:
        return "Division by zero is not valid"
    except TypeError:
        return "Invalid input for division"
    
def power(a,b):
    try:
        return a**b
    except TypeError:
        return "Invalid input for power calculation"
