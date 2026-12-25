raw = input("Enter your age: ")

# contains code that might raise an exception
try:
    age = int(raw)
# handles an exception
except ValueError as e:
    print(f"Invalid age: {e}")
# Executes if try completes without an exception
else:
    print(f"Your age is {age}")
# Executes during normal exception handling, regardless of success or failure
finally:
    print("Age validation completed.")
    
# Handling multiple exceptions
inputs = ["123", "hello", None]

for raw in inputs:
    try:
        value = int(raw)
    except (ValueError, TypeError) as e:
        print(f"bad input: {e}")
    else:
        print(f"Converted value: {value}")
        
# You can handle different exceptions seperately if they require different actions

try:
    value = int(raw)
except ValueError:
    print("Please enter a valid number.")
except TypeError:
    print("Input cannot be None.")
except Exception as e:
    print(f"Unexcepted Error: {e}")