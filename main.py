import numpy as np
from tqdm import tqdm


def sum(a, b):
    return a + b


def loop(n):
    count = 0
    for i in tqdm(range(n)):
        for j in range(n):
            count += 1

    return count


def main():
    a = 15
    b = 10
    print(sum(a, b))
    n = 10000


if __name__ == "__main__":
    main()
