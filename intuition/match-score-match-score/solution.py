def match(taste, movie):
    return sum(t * m for t, m in zip(taste, movie))