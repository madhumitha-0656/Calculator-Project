import math
from datetime import datetime

history_file = "history.txt"


# ------------------ Timestamp ------------------ #
def timestamp():
    return datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")


# ------------------ Basic operations ------------------ #
def add(nums):
    return sum(nums)

def subtract(nums):
    result = nums[0]
    for n in nums[1:]:
        result -= n
    return result

def multiply(nums):
    result = 1
    for n in nums:
        result *= n
    return result

def divide(nums):
    result = nums[0]
    for n in nums[1:]:
        if n == 0:
            return "Error! Division by zero not possible."
        result /= n
    return result


# ------------------ Scientific operations ------------------ #
def scientific_operation(choice, num):
    if choice == '5':
        return math.sin(math.radians(num))
    if choice == '6':
        return math.cos(math.radians(num))
    if choice == '7':
        return math.tan(math.radians(num))
    if choice == '8':
        if num <= 0:
            return "Error! Log undefined for non-positive numbers."
        return math.log10(num)
    if choice == '9':
        if num < 0:
            return "Error! Cannot take square root of negative number."
        return math.sqrt(num)
    if choice == '10':
        return num ** 2
    if choice == '11':
        return num ** 3


# ------------------ Save to history.txt ------------------ #
def save_to_history(text):
    with open(history_file, "a") as f:
        f.write(text + "\n")


# ------------------ Show history ------------------ #
def show_history():
    try:
        with open(history_file, "r") as f:
            contents = f.read()
            if contents.strip() == "":
                print("\nNo history yet.")
            else:
                print("\n===== HISTORY =====")
                print(contents)
    except FileNotFoundError:
        print("\nNo history found.")


# ------------------ Main calculator ------------------ #
def calculator():
    while True:
        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Sin")
        print("6. Cos")
        print("7. Tan")
        print("8. Log10")
        print("9. Square Root")
        print("10. Square")
        print("11. Cube")
        print("----------------------")
        print("12. View History")
        print("13. Exit")

        choice = input("\nEnter your choice: ")

        if choice == '13':
            print("Goodbye!")
            break

        if choice == '12':
            show_history()
            continue

        # Basic operations — multiple numbers
        if choice in ['1', '2', '3', '4']:
            nums_input = input("Enter numbers separated by space: ")
            try:
                nums = list(map(float, nums_input.split()))
            except:
                print("Invalid input. Use numbers only.")
                continue

            if len(nums) < 2:
                print("At least 2 numbers required!")
                continue

            if choice == '1':
                result = add(nums)
                expression = " + ".join(map(str, nums))

            elif choice == '2':
                result = subtract(nums)
                expression = " - ".join(map(str, nums))

            elif choice == '3':
                result = multiply(nums)
                expression = " × ".join(map(str, nums))

            elif choice == '4':
                result = divide(nums)
                expression = " ÷ ".join(map(str, nums))

            final_text = f"{timestamp()} {expression} = {result}"
            save_to_history(final_text)

            print("Result:", result)
            continue

        # Scientific operations — single number
        if choice in ['5', '6', '7', '8', '9', '10', '11']:
            try:
                num = float(input("Enter number: "))
            except:
                print("Invalid number!")
                continue

            result = scientific_operation(choice, num)

            final_text = f"{timestamp()} Operation({choice}) on {num} = {result}"
            save_to_history(final_text)

            print("Result:", result)
            continue

        print("Invalid choice! Try again.")
        

# Run the program
calculator()
