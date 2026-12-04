def main():
    item_price = -2.99
    quantity = -3
    print(f"{quantity} items at ${item_price} each is:")
    print(f"${calc_subtotal(item_price, quantity)}")


def calc_subtotal(price: float, quantity: int) -> float:
    """Calculate the subtotal for a single item in a cart.
    
    Args:
        price: The price of a single item.
        quantity: Number of a particular item in the cart.

    Returns:
        The subtotal
    """
    if price < 0:
        raise ValueError("Price cannot be negative.")
    if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

    return price * quantity
#on line 19 its a valuerror and it says that price cannot be negative and it was caused because the price <0
# i see only the first one because after it hits that line, it ends the code


if __name__ == "__main__":
    main()
