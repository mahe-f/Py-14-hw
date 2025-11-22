age_input = input("Enter your age: ")

# Step 1: Check if input is a valid integer (only digits)
if age_input.isdigit():
    age = int(age_input)

    # Step 2: Check odd or even
    if age % 2 == 0:
        print("The age is even.")
    else:
        print("The age is odd.")

else:
    print("Value Error: Please enter a valid whole number (no decimals or letters).")
