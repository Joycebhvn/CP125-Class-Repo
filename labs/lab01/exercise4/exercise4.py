def get_hourly_rate(vechicle_type, hour):
    if vechicle_type == "Electric":
        return 2.00
    elif vechicle_type == "Hybrid":
        if hour >= 22 or hour <= 6:
            return 5.00
        else:
            return 2.00
    else:
        return 5.00
