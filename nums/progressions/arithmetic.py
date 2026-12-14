import sys


class Arithmetic:

    def __init__(self, a1: int):
        self.a1 = a1

    def get_item(self, d: int, n: int) -> int:
        return self.a1 + d * (n - 1)

    def get_sum(self, an: int, n: int) -> int | float:
        return ((self.a1 + an) * n) / 2

def print_help():
    print("Usage (An item): python " + sys.argv[0] + " i <a1> <d> <n>")
    print("Usage (sum of n items): python " + sys.argv[0] + " s <a1> <an> <n>")


if __name__ == "__main__":

    if len(sys.argv) < 4:
        print_help()
        exit(1)

    a1 = int(sys.argv[2])
    mode = sys.argv[1]
    ap = Arithmetic(a1)

    if mode == "i":
        d = int(sys.argv[3])
        n = int(sys.argv[4])
        print(ap.get_item(d,n))
    elif mode == "s":
        an = int(sys.argv[3])
        n = int(sys.argv[4])
        print(ap.get_sum(an,n))
    else:
        print_help()
        exit(2)


