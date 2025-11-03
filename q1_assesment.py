"""
Year 1 Python — Modular Assessment (Student Template)

INSTRUCTIONS
- Work in this single file. Each exercise has its own function: ex01() … ex14().
- Read the docstring under each function for the prompt, constraints, and tasks evaluated.
- Write your code where it says TODO. Do not delete the function headers or docstrings.
- Use descriptive variable names and add brief comments where useful.
- When finished, run the file and verify each exercise works as specified.
- Commit and push to a PUBLIC GitHub repo.

NOTE
- If an exercise asks for input, make your function handle that input and print the required output.
- Keep each exercise independent; do not rely on global state from other exercises.
"""

# ---------- Exercise 1 ----------


def ex01():
    """
    Exercise 1 — Basic I/O & Variables
    Prompt: Ask the user for their first name and their age. Print: "Hello, <name>! Next year you will be <age+1>."
    Constraints:
      - Use input() and print().
      - Convert age to int before adding.
    Evaluates tasks: 3, 4
    """
    # TODO: Implement per prompt
    name = input("Enter Name: ")
    while True:
        age = input("Enter Age: ")
        try:
            age = int(age)
            break
        except ValueError:
            print("Invalid Input")
    print(f"Hello, {name}! Next year you will be {age+1}.")
    print()
    

# ---------- Exercise 2 ----------


def ex02():
    """
    Exercise 2 — Arithmetic, Type Conversion, Rounding
    Prompt: Ask for a price (float) and a quantity (int). Compute subtotal, 6% tax, and total. Display each on its own line, rounded to two decimals.
    Constraints:
      - Use round(value, 2) for display.
      - Use only numeric operators (+ - * /).
    Evaluates tasks: 5, 6
    """
    # TODO: Implement per prompt
    while True:
        price = input("Enter the price of an item: ")
        try:
            price = round(float(price), 2)
            break
        except ValueError:
            print("Invalid Input")
    while True:
        amount = input("Enter the quantity of the item: ")
        try:
            amount = int(amount)
            break
        except ValueError:
            print("Invalid Input")
    total = price * amount
    print(round(total, 2))
    print(round(total*0.06, 2))
    print(round(total + (total*0.06), 2))
    print()
    

# ---------- Exercise 3 ----------


def ex03():
    """
    Exercise 3 — String Methods & Formatting
    Prompt: Input a full name like "  aLeX JoRdan  ". Output lines for:
      - Cleaned full name in title case (no extra spaces)
      - First and last name with no leading or trailing spaces in UPPER CASE
      - Character count (excluding spaces)
    Constraints:
      - Use .strip(), .title(), .upper(), .replace() or similar.
      - Show counts using len().
    Evaluates tasks: 7, 8, 9
    """
    # TODO: Implement per prompt
    name = input("Enter Name: ").strip()
    print(name.title())
    print(name.upper())
    print(len(name))
    print()

# ---------- Exercise 4 ----------


def ex04():
    """
    Exercise 4 — Comparisons & Conditionals
    Prompt: Ask for a test score (0–100). Print a letter grade using standard bands (A/B/C/D/F)
            Bands: A = 93–100, B = 86–93, C = 78–85, D = 70–77, F = below 70.
    Constraints:
      - Use if/elif/else.
      - Validate that input is within 0–100; if not, print "Invalid".
    Evaluates tasks: 10, 17
    """
    # TODO: Implement per prompt
    while True:
        grade = input("Enter Grade: ")
        try:
            grade = float(grade)
            if grade >= 0 and grade <= 100:
                break
            else:
                print("Invalid Input")
        except ValueError:
            print("Invalid Input")
    if grade >= 93:
        grade = "A"
    elif grade < 93 and grade >= 86:
        grade = "B"
    elif grade < 86 and grade >= 78:
        grade = "C"
    elif grade < 78 and grade >= 70:
        grade = "D"
    else:
        grade = "F"
    print(grade)
    print()
        
    
    

# ---------- Exercise 5 ----------


def ex05():
    """
    Exercise 5 — Logical Operators
    Prompt: Ask if the user has a ticket (y/n) and if they arrived on time (y/n).
            Rules:
              - ticket AND on time  -> "Admitted"
              - ticket AND NOT on time -> "Late check-in"
              - else -> "Denied"
    Constraints:
      - Use and, or, not with booleans derived from y/n.
    Evaluates tasks: 18
    """
    # TODO: Implement per prompt
    while True:
        ticket = input("Do you have a ticket? (Y/N): ").upper()
        if ticket == "Y" or ticket == "N":
            break
        else:
            print("Invalid Input")
    while True:
        time = input("Did you arrive on time? (Y/N): ").upper()
        if time == "Y" or time == "N":
            break
        else:
            print("Invalid Input")
    if ticket == "Y" and time == "Y":
        print("Admitted.")
    elif ticket == "Y" and time == "N":
        print("Late Check-In.")
    else:
        print("Denied.")
    print()

# ---------- Exercise 6 ----------


def ex06():
    """
    Exercise 6 — Input Validation with while
    Prompt: Keep asking for a positive integer until the user enters one. Then print "Thanks! You entered <n>."
    Constraints:
      - Must use a while loop for validation.
    Evaluates tasks: 19
    """
    # TODO: Implement per prompt
    while True:
        num = input("Enter a positive integer: ")
        try:
            num = int(num)
            if num > 0:
                break
            else:
                print("Invalid Input")
        except ValueError:
            print("Invalid Input")
    print(f"Thanks! You entered {num}")
    print()

# ---------- Exercise 7 ----------


def ex07():
    """
    Exercise 7 — Sentinel Loop & Aggregation
    Prompt: Repeatedly ask for item prices until the user enters 'q'.
            Print the number of items and the average price (2 decimals). If no items were entered, print "No data".
    Constraints:
      - Use a while + sentinel ('q').
      - Track count and sum.
      - 2 decimals can be printed with number:.2f
    Evaluates tasks: 6, 9
    """
    # TODO: Implement per prompt
    prices = []
    total = 0
    while True:
        while True:
            price = input("Enter a price (q to quit): ")
            try:
                if price == "q":
                    break
                else:
                    price = float(price)
                    break
            except ValueError:
                print("Invalid Input")
        if price == "q":
            break
        else:
            prices.append(price)
    if len(prices) == 0:
        print("No Data")
    else:
        for i in range(len(prices)):
            print(f"{prices[i]:.2f}")
            total += prices[i]
        print(f"Number of Items: {len(prices)}")
        print(f"Total: {total:.2f}")
        print(f"Avg Price: {(total / len(prices)):.2f}")
    print()

    

        

# ---------- Exercise 8 ----------


def ex08():
    """
    Exercise 8 — for + range
    Prompt: Ask for a positive integer n (≤ 20). Print the squares of 1..n.
    Constraints:
      - Use for in range(1, n+1).
      - If n is out of bounds (0 <= n <= 20) or not an integer (use try/except for ValueError or TypeError), print "Invalid".
      - Make sure to throw (raise the exception) if n is out of bounds or not a number
      - Print appropriate (different) messages based on the error
    Evaluates tasks: 29, 53
    """
    # TODO: Implement per prompt
    while True:
        num = input("Enter an integer between 1 and 20: ")
        try:
            num = int(num)
            if 0 < num <= 20:
                break
            else:
                print("Invalid Input - Not in range")
        except ValueError:
            print("Invalid Input - Not an int")
    for i in range(1, num+1):
        print(i**2)
    print()


# ---------- Exercise 9 ----------


def ex09():
    """
    Exercise 9 — Lists: Build, Index, Membership
    Prompt: Use a loop to have the user enter foods until they type 'q'. Then:
      - Store each food in a list (trim spaces).
      - After 'q', print: first item, last item, list length.
      - Ask for a query food and print whether it's in the list (case-insensitive).
    Constraints:
      - Use .strip(), 'in'.
    Evaluates tasks: 5, 8, 29
    """
    # TODO: Implement per prompt
    foods = []
    while True:
        food = input("Enter a Food (q to quit): ").strip()
        if food.lower() == "q":
            break
        else:
            foods.append(food)
    print(foods[0])
    print(foods[-1])
    print(len(foods))
    food_search = input("Enter a food to check if its in the list (Case Sensitive): ")
    if food_search in foods:
        print(f"{food_search} is in the list.")
    else:
        print(f"{food_search} is not the list.")
    print()

# ---------- Exercise 10 ----------


def ex10():
    """
    Exercise 10 — Dictionaries: Simple Lookup
    Prompt: Create a dictionary of three state abbreviations to capitals (e.g., {"PA": "Harrisburg", ...}).
            Ask the user for a two-letter abbreviation (case-insensitive) and print the capital or "Unknown".
    Constraints:
      - Use dict literal, key normalization with .upper().
      - Use 'in' or .get().
    Evaluates tasks: 3, 7, 10
    """
    # TODO: Implement per prompt
    states = {
        "PA" : "Harrisburg",
        "AZ" : "Phoenix",
        "NM" : "Santa Fe"
    }
    state = input("Input a State (Abriviated): ").strip().upper()
    if state in states:
        print(states.get(state))
    else:
        print("Unknown")
    print()

# ---------- Exercise 12 ----------


def ex11():
    """
    Exercise 11 — Basic Error Handling (Try/Except)
    Prompt: Ask for two integers and print their quotient. If the user enters bad data or divides by zero,
            print a friendly error and re-prompt once.
    Constraints:
      - Use try/except (catch ValueError and ZeroDivisionError).
      - Only one retry needed.
    Evaluates tasks: 53
    """
    # TODO: Implement per prompt
    while True:
        num = input("Enter an integer: ")
        num2 = input("Enter an integer: ")
        try:
            num = int(num)
            num2 = int(num2)
            print(num / num2)
            break
        except ValueError:
            print("First or second number is not an integer, try again.")
        except ZeroDivisionError:
            print("Divided by 0, Try again.")
    print()


def main():
    """Call exercises here. Comment out any you’re not ready to run yet."""
    # Uncomment exercises as you complete them:
    ex01()
    ex02()
    ex03()
    ex04()
    ex05()
    ex06()
    ex07()
    ex08()
    ex09()
    ex10()
    ex11()
    pass


if __name__ == "__main__":
    main()
