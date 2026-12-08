def check_collision(x1, y1, w1, h1, x2, y2, w2, h2):
    if x2 > x1+w1:
        return False
    elif x1 > x2+w2:
        return False
    elif