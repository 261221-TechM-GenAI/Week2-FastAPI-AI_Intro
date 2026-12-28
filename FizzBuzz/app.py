""" Your coding challenge expects you to write and call a function, but it DOESN'T tell you to use the input() function
you'll call input() and the test cases will pass in the input for you.


def main():
    ____ = input()

    [other logic here]

main()

"""

# What is the FizzBuzz sequence from 1 to N

"""
FizzBuzz is a simple programming exercise:
Numbers divisible by 3 → "Fizz"
Numbers divisible by 5 → "Buzz"
Numbers divisible by both → "FizzBuzz"
All others → the number itself
"""

# ON the coding challenge, there will be X amount of test cases, and each test case tests a different input
# Your score is a result of your total passing tests

def fizzbuzz(n):

    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

fizzbuzz(15)

print("================================")

def coolfizzbuzz(n):
    for i in range(1, n + 1):
        print(
            "FizzBuzz" if i % 15 == 0
            else "Fizz" if i % 3 == 0
            else "Buzz" if i % 5 == 0
            else i
        )

print(coolfizzbuzz(20))