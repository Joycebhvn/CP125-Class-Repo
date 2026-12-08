def is_budget_sufficient(one_way_km, budget):
    round_trip = one_way_km *2
    fuel = (round_trip/10) * 2
    if fuel <= budget:
        return True
    else:
        return False

