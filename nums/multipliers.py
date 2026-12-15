
from typing import List


def ferma(n: int) -> List[int]:

    if n % 2 == 0:
        return [2, n // 2]

    n_square = n ** 0.5

    if n_square == int(n_square):
        return [n_square, n_square]

    x = int(n ** 0.5) + 1
    maybe_int_square = (x * x - n) ** 0.5

    while not maybe_int_square == int(maybe_int_square):
        x += 1
        maybe_int_square = (x * x - n) ** 0.5

    y = int((x * x - n) ** 0.5)
    a = x - y
    b = x + y

    return [a, b]

if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python "  + sys.argv[0] + " n")
        exit(1)

    n = int( sys.argv[1])
    print(ferma(n))
