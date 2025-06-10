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
