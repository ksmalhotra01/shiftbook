# ShiftBook

A terminal app for running a restaurant shift: taking orders across 10 tables, closing bills with tax, tips and splits, and printing an end-of-shift report.

I've worked in restaurants for five years (bartending, serving and front-of-house management), so ShiftBook is built around how a real shift runs. I'm writing it myself, one stage at a time, as I learn Python.

## What it does

- Starts a shift with the server's name, the date and the current hour
- Main menu: take an order, view a table, close a table or end the shift
- 10 tables, each holding its own order
- 8-item menu with item codes; type `menu` to see it, `undo` to remove the last item, `done` to finish the order
- Alcohol items ask for an age check before they're added
- Happy hour pricing based on the hour the shift is logged at
- Closing a table shows suggested tips (15%, 20%, 25%), adds 15% tax and the tip, splits the bill between any number of people, and prints a receipt
- End of shift reports items sold plus total sales, tax and tips
- Number inputs are validated, so bad input asks again instead of crashing
- Core functions are checked with `assert` tests

## Run it

Needs Python 3.10 or newer. No packages to install.

```
python shiftbook.py
```

## Example

```
Enter
1 to Take order
2 to View table
3 to Close table
4 to End shift
3
Enter table number: 1
------- TABLE 1 RECEIPT -------
D1 x1           $3.00
D2 x2           $15.00
W1 x2           $30.00
Subtotal    $48.00
Tax (15%)   $7.20
Tip (12%)   $5.76
Total       $60.96
Each of the 1 pays      $60.96
```

## How it's built

ShiftBook grows in stages. Each stage adds one feature using the next Python concept:

| Stage | Added |
|---|---|
| S1 to S4 | Banner, menu lookup, pricing rules, bill with tax and tip |
| S5 to S7 | Order loop, tips and bill splitting, orders as lists with undo and receipt |
| S8 | 10 tables and the main action loop |
| S9 | Refactored into functions |
| S10 | Input helpers so number input can't crash the program |
| S11 | Menu and tables as dictionaries, items sold tally, shift totals |
| S12 to S14 (next) | Tuples and sets, sorted end-of-shift report, full acceptance test |

**Current stage:** S11 complete. Everything listed above through S11 works.

## What's next

- **v2:** classes, error handling, saving shifts to JSON and then SQLite, and a pytest test suite
- **Later:** a Django and PostgreSQL API, a React frontend, and deployment on AWS
