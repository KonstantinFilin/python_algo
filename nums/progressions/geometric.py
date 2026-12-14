import sys, math


class Geometric:

    def __init__(self, a1: float, q: float) -> None:
        self.a1 = a1
        self.q = q

    def get_item(self, n: int) -> float:
        return self.a1 * math.pow(self.q, n - 1)

    def get_sum(self, n: int) -> float:
        if self.q == 1:
            return  n * self.a1

        an = self.get_item(n)
        return (an * self.q - self.a1) / (self.q - 1)

    def get_sum_infinity(self) -> float:
        if self.q == 1:
            return  float("inf")

        return self.a1 / (1 - self.q)

def print_help():
    print("Usage (An item): python " + sys.argv[0] + " i <a1> <q> <n>")
    print("Usage (sum of n items): python " + sys.argv[0] + " s <a1> <q> <n>")
    print("Usage (sum of infinity items): python " + sys.argv[0] + " si <a1> <q>")


if __name__ == "__main__":

    if len(sys.argv) < 3:
        print_help()
        exit(1)

    mode = sys.argv[1]
    a1 = float(sys.argv[2])
    q = float(sys.argv[3])
    gp = Geometric(a1, q)

    if mode in ["i", "s"] and len(sys.argv) < 4:
        print_help()
        exit(2)

    if mode == "i":
        n = int(sys.argv[4])
        print(gp.get_item(n))
    elif mode == "s":
        n = int(sys.argv[4])
        print(gp.get_sum(n))
    elif mode == "si":
        print(gp.get_sum_infinity())
    else:
        print_help()
        exit(3)
