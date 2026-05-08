import math

def minimax(d, i, m, s, t):

    if d == t:
        return s[i]

    if m:
        return max(
            minimax(d + 1, i * 2, False, s, t),
            minimax(d + 1, i * 2 + 1, False, s, t)
        )

    else:
        return min(
            minimax(d + 1, i * 2, True, s, t),
            minimax(d + 1, i * 2 + 1, True, s, t)
        )


s = [3, 5, 2, 9, 12, 5, 23, 23]

t = int(math.log(len(s), 2))

a = minimax(0, 0, True, s, t)

print("Optimal Value is:", a)