import random
import time

def binary_search(arr, target):
    """
    Реализация бинарного поиска.
    Асимптотика: O(log n)
    """
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]
        if guess == target:
            return mid
        if guess > target:
            high = mid - 1
        else:
            low = mid + 1
    return -1

def standard_search(arr, target):
    """
    Линейный поиск (стандартный оператор in или index в Python).
    Асимптотика: O(n)
    """
    try:
        return arr.index(target)
    except ValueError:
        return -1


if __name__ == "__main__":

    size = 1_000_000
    data = sorted([random.randint(0, 100_000_000) for _ in range(size)])
    target = data[random.randint(0, size-1)] 

    print(f"Размер массива: {size} элементов")
    print(f"Ищем элемент: {target}")

    start_time = time.perf_counter()
    idx_bin = binary_search(data, target)
    bin_time = time.perf_counter() - start_time
    print(f"Бинарный поиск: индекс {idx_bin}, время {bin_time:.6f} сек")

    start_time = time.perf_counter()
    idx_std = standard_search(data, target)
    std_time = time.perf_counter() - start_time
    print(f"Стандартный поиск: индекс {idx_std}, время {std_time:.6f} сек")

    if bin_time < std_time:
        print(f"Бинарный поиск быстрее в {std_time / bin_time:.2f} раз")