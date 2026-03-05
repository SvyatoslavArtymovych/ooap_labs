import time

from logger import LoggerSingleton


def run_sort(name, sort_func, data):
    logger = LoggerSingleton()

    start = time.perf_counter()
    sort_func(data)
    end = time.perf_counter()

    logger.log(f"{name}: {end - start:.6f} seconds")
    print(f"{name} finished")
