# Customers can order pie in this CLI app that takes some user input()

def order_pie():
    order = input("""
    What pie would you like to order?

    -Apple
    -Cherry
    -Pumpkin 

    >>>""")

    print(order)

    # We have 3 valid choices here, and infinite invalid choices
    # Let's raise an exception if the user gives an invalid pie

    if order.lower() not in ["apple", "cherry", "pumpkin"]:
        raise ValueError(f"{order} is not a valid pie choice. GET OUT!")

    print(f"Here's your {order} pie!")



# Calling the function with a try/except/finally block to handle any raised exception

try:
    order_pie()
except ValueError as e:
    print(f"Error occurred! {e}")
except Exception as e:
    print("Generic Error occurred! This is a common catch-all at the end of an except chain")
finally:
    print("I will run no matter what!")


print("The app still runs! The app hasn't stopped because we handled the exception")