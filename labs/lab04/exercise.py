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