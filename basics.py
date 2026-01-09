def calculate_discount(price, is_member):
    """
    Returns the discounted price.
    Members receive a 10% discount.
    """
    if is_member == True:
        return price - (price * 0.10)
    else:
        return price
