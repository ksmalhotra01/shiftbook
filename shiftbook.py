RESTAURANT_NAME = "THE HARBOUR GRILL"
TAX_RATE = 0.15
TABLES = {1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: [], 9: [], 10: []}
items_sold = {}
shift_totals = {"tax": 0, "tips": 0, "sale": 0}
SEPARATOR = "=" * 30
MENU = {
    "B1": {"name": "Classic Burger", "price": 16.00, "is_alcohol": False},
    "F1": {"name": "Fish & Chips", "price": 19.00, "is_alcohol": False},
    "S1": {"name": "Caesar Salad", "price": 13.00, "is_alcohol": False},
    "W1": {"name": "Wings (1 lb)", "price": 15.00, "is_alcohol": False},
    "P1": {"name": "Fries", "price": 6.00, "is_alcohol": False},
    "D1": {"name": "Soft Drink", "price": 3.00, "is_alcohol": False},
    "D2": {"name": "Draft Beer", "price": 7.50, "is_alcohol": True},
    "D3": {"name": "House Wine", "price": 9.00, "is_alcohol": True},
}


def run_tests():
    assert find_item("D2") == {
        "name": "Draft Beer",
        "price": 7.5,
        "is_alcohol": True,
    }, "WRONG ITEM RETURNED"
    assert line_total(7.5, 2, True, 17) == 11.0, "WRONG!!"
    assert tax_for(200) == 30.00, "tax_for(200) should be 30.0"
    assert tip_for(49.0) == 7.35, "WRONG"
    assert split_bill(299, 9) == 33.22, "WRONG!!"


def split_bill(total, people=1):
    return round(total / people, 2)


def tax_for(subtotal):
    return round(subtotal * TAX_RATE, 2)


def tip_for(subtotal, tip_percent=15):
    return round(subtotal * tip_percent / 100, 2)


def show_menu():
    for i, code in enumerate(MENU):
        print(f"{i+1}   {code}  {MENU[code]["name"]}    ${MENU[code]["price"]:.2f}")


def ask_int(prompt, low, high):
    while True:
        answer = input(prompt).strip().lower()
        if answer.isdigit() and int(answer) in range(low, high + 1):
            return int(answer)
        print(f"Enter a whole number between {low} and {high}.")


def ask_percent(prompt, low=0, high=30):
    while True:
        answer = input(prompt).strip().replace("%", "")
        if answer.isdigit() and int(answer) in range(low, high + 1):
            return int(answer)
        print(f"Enter a number between {low} and {high}.")


def find_item(item_code):
    return MENU.get(item_code)


def line_total(price, qty, is_alcohol, hour):
    total = 0
    if hour in [16, 17] and is_alcohol:
        price -= 2
    total = qty * price
    return total


def print_receipt(table_number, current_hour, tip_percent, split_num, order):
    subtotal = 0
    print(f"------- TABLE {(table_number)} RECEIPT -------")
    for i in range(len(order)):
        result = find_item(order[i][0])
        line_total_func = line_total(
            result["price"], order[i][1], result["is_alcohol"], current_hour
        )
        print(f"{order[i][0]} x{order[i][1]}           ${line_total_func:.2f}")
        subtotal += line_total_func
    tip = tip_for(subtotal, tip_percent)
    tax = tax_for(subtotal)
    total = subtotal + tax + tip
    print(f"Subtotal    ${subtotal:.2f}")
    print(f"Tax ({(TAX_RATE*100):.0f}%)   ${tax:.2f}")
    print(f"Tip ({tip_percent:.0f}%)  ${tip:.2f}")
    print(f"Total       ${total:.2f}")
    individual_share = split_bill(total, split_num)
    print(f"Each of the {split_num} pays      ${individual_share:.2f}")


run_tests()
print(f"{SEPARATOR}\n{RESTAURANT_NAME} · ShiftBook\n{SEPARATOR}")
server_name = input("Enter Your Name: ")
shift_date = input("Enter shift date:  ")
current_hour = ask_int("Enter the current hour(0-23): ", 0, 23)
print(f"Shift started:   {server_name} · {shift_date}")
shift_end = False
while not shift_end:

    action = ask_int(
        "Enter \n1 to Take order \n2 to View table \n3 to Close table \n4 to End shift \n",
        1,
        4,
    )

    if action == 1:

        table_number = ask_int("Enter the table number: ", 1, 10)
        done = False
        while not done:
            item_code = (
                input(
                    "Enter the code of the item or type done or type undo to remove the last item: "
                )
                .strip()
                .upper()
            )

            can_serve = True
            found = False
            if item_code == "DONE":
                break
            elif item_code == "MENU":
                show_menu()
                found = True
                can_serve = False

            elif item_code == "UNDO":
                if TABLES[table_number]:
                    print(f"{TABLES[table_number].pop()} was removed")
                    can_serve = False
                    found = True
                else:
                    print("Nothing to undo.")
                    can_serve = False
                    found = True
            if not found:
                result = find_item(item_code)
                if result is not None:
                    item = result["name"]
                    price = result["price"]
                    alcohol = result["is_alcohol"]
                    found = True
                else:
                    print("Unknown code")
                    can_serve = False

            if can_serve and alcohol:
                age_question = input("Are you 19+? : ").strip()
                if age_question.lower() != "y" and age_question.lower() != "yes":
                    can_serve = False
                    print("Cannot serve alcohol")

            if can_serve:
                quantity = ask_int("Enter the quantity of the item: ", 1, 20)

                line_total_func = line_total(
                    result["price"], quantity, result["is_alcohol"], current_hour
                )
                print(f"Added: {item} x{quantity} ${line_total_func:.2f}")
                table_summary = [item_code, quantity]
                TABLES[table_number].append(table_summary)

    elif action == 2:

        table_number = ask_int("Enter table number: ", 1, 10)

        order = TABLES[table_number]
        subtotal = 0
        if not order:
            print(f"No orders on table {table_number}")
        else:
            for i in range(len(order)):
                result = find_item(order[i][0])
                line_total_func = line_total(
                    result["price"], order[i][1], result["is_alcohol"], current_hour
                )
                item_name = result["name"]
                item_q = order[i][1]
                print(f"{item_name} x {item_q}    ${line_total_func:.2f}")
                subtotal += line_total_func
            print(f"SUBTOTAL: ${subtotal:.2f}")

    elif action == 3:

        table_number = ask_int("Enter table number: ", 1, 10)

        order = TABLES[table_number]
        subtotal = 0
        if not order:
            print("No orders on this table")
        else:
            for i in range(len(order)):
                result = find_item(order[i][0])
                items_sold[order[i][0]] = items_sold.get(order[i][0], 0) + order[i][1]
                line_total_func = line_total(
                    result["price"], order[i][1], result["is_alcohol"], current_hour
                )
                subtotal += line_total_func
            print(f"Subtotal    ${subtotal:.2f}")
            for i in range(15, 30, 5):
                print(f"Suggested Tips: {i}% ${tip_for(subtotal,i):.2f}")
            tip_percent = ask_percent("Enter the tip percentage: ")
            split_num = ask_int("How many people are splitting the bill?: ", 1, 20)
            shift_totals["sale"] += subtotal
            shift_totals["tax"] += tax_for(subtotal)
            shift_totals["tips"] += tip_for(subtotal, tip_percent)
            print_receipt(table_number, current_hour, tip_percent, split_num, order)
            TABLES[table_number] = []

    elif action == 4:
        shift_end = True
        print((items_sold))
        print(shift_totals)
        print("Goodbye")
    else:
        print(" Please select a valid choice")
# PS C:\rebuild> & 'C:\Users\karan\AppData\Local\Programs\Python\Python312\python.exe' '"c:/rebuild/Phase 0/shiftbook.py"'
# ==============================
# THE HARBOUR GRILL · ShiftBook
# ==============================
# Enter Your Name: karan
# Enter shift date:  1
# Enter the current hour(0-23): 1
# Shift started:   karan · 1
# Enter
# 1 to Take order
# 2 to View table
# 3 to Close table
# 4 to End shift
# 1
# Enter the table number: 1
# Enter the code of the item or type done or type undo to remove the last item: d1
# Enter the quantity of the item: 1
# Added: Soft Drink x1 $3.00
# Enter the code of the item or type done or type undo to remove the last item: d2
# Are you 19+? : y
# Enter the quantity of the item: 1
# Added: Draft Beer x1 $7.50
# Enter the code of the item or type done or type undo to remove the last item: d3
# Are you 19+? : y
# Enter the quantity of the item: 1
# Added: House Wine x1 $9.00
# Enter the code of the item or type done or type undo to remove the last item: done
# Enter
# 1 to Take order
# 2 to View table
# 3 to Close table
# 4 to End shift
# 1
# Enter the table number: 2
# Enter the code of the item or type done or type undo to remove the last item: w1
# Enter the quantity of the item: 1
# Added: Wings (1 lb) x1 $15.00
# Enter the code of the item or type done or type undo to remove the last item: p1
# Enter the quantity of the item: 4
# Added: Fries x4 $24.00
# Enter the code of the item or type done or type undo to remove the last item: s1
# Enter the quantity of the item: 4
# Added: Caesar Salad x4 $52.00
# Enter the code of the item or type done or type undo to remove the last item: done
# Enter
# 1 to Take order
# 2 to View table
# 3 to Close table
# 4 to End shift
# 3
# Enter table number: 1
# Subtotal    $19.50
# Suggested Tips: 15% $2.92
# Suggested Tips: 20% $3.90
# Suggested Tips: 25% $4.88
# Enter the tip percentage: 12
# How many people are splitting the bill?: 1
# ------- TABLE 1 RECEIPT -------
# D1 x1           $3.00
# D2 x1           $7.50
# D3 x1           $9.00
# Subtotal    $19.50
# Tax (15%)   $2.92
# Tip (12%)  $2.34
# Total       $24.76
# Each of the 1 pays      $24.76
# Enter
# 1 to Take order
# 2 to View table
# 3 to Close table
# 4 to End shift
# 3
# Enter table number: 2
# Subtotal    $91.00
# Suggested Tips: 15% $13.65
# Suggested Tips: 20% $18.20
# Suggested Tips: 25% $22.75
# Enter the tip percentage: 10
# How many people are splitting the bill?: 1
# ------- TABLE 2 RECEIPT -------
# W1 x1           $15.00
# P1 x4           $24.00
# S1 x4           $52.00
# Subtotal    $91.00
# Tax (15%)   $13.65
# Tip (10%)  $9.10
# Total       $113.75
# Each of the 1 pays      $113.75
# Enter
# 1 to Take order
# 2 to View table
# 3 to Close table
# 4 to End shift
# 4
# {'D1': 1, 'D2': 1, 'D3': 1, 'W1': 1, 'P1': 4, 'S1': 4}
# {'tax': 16.57, 'tips': 11.44, 'sale': 110.5}
# Goodbye
# PS C:\rebuild>
