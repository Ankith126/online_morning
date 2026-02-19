def solve(meal_cost, tip_percent, tax_percent):
    # Calculate tip and tax
    tip = meal_cost * tip_percent / 100
    tax = meal_cost * tax_percent / 100
    
    # Total cost
    total_cost = meal_cost + tip + tax
    
    # Print rounded result
    print(round(total_cost))


if __name__ == '__main__':
    meal_cost = float(input())
    tip_percent = int(input())
    tax_percent = int(input())

    solve(meal_cost, tip_percent, tax_percent)
