def count_above_average (marks):
    if len(marks) == 0:
        return 0
    average = sum(marks) / len(marks)
    above_average = []

    for mark in marks:
        if mark > average:
            above_average.append(mark)

    print(len(above_average)) 