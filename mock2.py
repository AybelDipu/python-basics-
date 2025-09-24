# Program to check even/odd, positive/negative, and find square & cube of numbers

n = int(input('Enter a number: '))

def main():
    """Check if a number is even or odd and print the result.""" 
    if n % 2 == 0:
        print('even')
    else:
        print('odd')

main()

x = int(input('Enter a number: '))

def positive_negative():
    """Check whether a number is positive or negative"""  
    if x > 0:
        print('positive')
    else:
        print('negative')

positive_negative()

y = int(input('Enter a number: '))

def square():
    # prints the square of the number entered by the user
    print(y * y)

square()

z = int(input('Enter a number: '))

def cube():
    #prints the cube of the number entered by the user
    print(z * z * z)

cube()