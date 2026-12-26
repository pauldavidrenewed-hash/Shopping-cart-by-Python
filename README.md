# Shopping-cart-by-Python

A simple command-line Python program that takes an order, calculates the total and asks whether payment has been made.

## Features

- Asks for the item and quantity
- Calculates the total at a fixed price of 6075.99 per item
- Shows payment instructions
- Records a yes/no answer about payment

## Requirements

- Python 3.6 or later (no extra packages)

## Usage

Save the code as `shopping_cart.py`, then run:

```bash
python shopping_cart.py
```

On Windows, you can use `py shopping_cart.py`.

## Example

```
what would you like to order?bag
price of a bag is $6075.99
How many bags would you like to order?2
Total is $12151.98. Make payment to "<account details>"
have you made payment?yes
payment made
```

## Limitations

- Every item has the same price.
- The quantity must be a whole number, or the program stops with an error.
- Payment answers must be lowercase `yes` or `no`.
- Payment is not verified; the program relies on the user's answer.
