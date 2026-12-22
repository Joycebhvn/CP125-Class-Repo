#Exercise 6
def find_overdraft_days(balance, transactions):
    days = []
    for i in range(len(transactions)):
        balance += transactions[i]
        if balance < 0:
            days.append(i)
    return days

#Exercise 7
def get_dry_spells(rainfall):
    dry_spells = []
    count = 0
    for rain in rainfall:
        if rain == 0:
            count += 1
        else:
            if count > 0:
                dry_spells.append(count)
                count = 0
    if count > 0:
        dry_spells.append(count)
    return dry_spells

def fing_longest_dry_spell(rainfall):
    dry_spells = get_dry_spells(rainfall)
    if len(dry_spells) == 0:
        return 0
    return max(dry_spells)

print(get_dry_spells([0,0,5,0,0,0,2,0]))
print(fing_longest_dry_spell([0,0,5,0,0,0,2,0]))

#Exercise 8
def find_personal_bests(time):
    personal_best = []
    if len(time) == 0:
        return personal_best

    best_time = time[0]
    personal_best.append(0)

    for i in range(1, len(time)):
        if time[i] < best_time:
            personal_best.append(i)
            best_time = time[i]
    return personal_best

print(find_personal_bests([60, 50, 55, 52]))