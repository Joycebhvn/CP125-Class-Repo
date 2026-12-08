
def get_rate_per_kg(destination):
    if destination == "Domestic":
        rate = 5
    else:
        rate = 15
    return rate
    

def get_express_charge(is_express):
    if is_express:
        charge = 10
    else:
        charge = 0 
    return charge
   

def calculate_shipping_quote(weight, destination, is_express):
    rate = get_rate_per_kg(destination)
    charge = get_express_charge(is_express)
    final = (weight * rate) + charge
    return final