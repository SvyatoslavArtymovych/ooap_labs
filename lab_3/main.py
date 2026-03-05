import random
import threading
from copy import deepcopy

from sorts import bubble_sort, shell_sort, quick_sort
from workers import run_sort


def main():
    SIZE = 5000
    data = [random.randint(0, 100000) for _ in range(SIZE)]

    threads = [
        threading.Thread(
            target=run_sort, args=("Bubble Sort", bubble_sort, deepcopy(data))
        ),
        threading.Thread(
            target=run_sort, args=("Shell Sort", shell_sort, deepcopy(data))
        ),
        threading.Thread(
            target=run_sort, args=("Quick Sort", quick_sort, deepcopy(data))
        ),
    ]

    for t in threads:
        t.start()

    for t in threads:
        t.join()


if __name__ == "__main__":
    main()
