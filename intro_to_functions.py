def calculate_discount(price, discount_percent):
    
 """ calculating discount based on a condtion """
 
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Get user input
try:
    original_price = float(input("Enter the original price of the item: "))
    discount_percentage = float(input("Enter the discount percentage: "))
    
    # Calculating final price
    final_price = calculate_discount(original_price, discount_percentage)
    
    # Displaying results
    if discount_percentage >= 20:
        print(f"Original price: ${original_price:.2f}")
        print(f"Discount applied: {discount_percentage}%")
        print(f"Final price after discount: ${final_price:.2f}")
    else:
        print(f"No discount applied (needs to be 20% or higher). Price remains: ${original_price:.2f}")

except ValueError:
    print("Invalid input. Please enter numeric values for price and discount.")
