def get_discount(price):
    if price>1000:
        return price-price*(10/100)
    return(price)