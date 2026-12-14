from typing import List
import sys

def digits_str(number: int)->List[int]:
    number_str: str = str(number)
    digits_str =  list(number_str)
    return list(map(int, digits_str))

def digits_math(number: int)->List[int]:
    digits = len(str(number))
    result = []

    while digits > 0:
        power = 10 ** (digits - 1)
        d1 = number // power
        number -= d1 * power
        digits -= 1
        result.append(d1)

    return result

def print_result(lst: List)->None:
    for l in lst:
        print(l)

if __name__ == '__main__':

    if len(sys.argv) < 2:
        print("Usage: python digits_math.py <number>")

    number = int(sys.argv[1])

    print(digits_str(number))
    print("="*10)
    print(digits_math(number))

