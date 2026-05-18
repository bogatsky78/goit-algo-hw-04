import timeit
import random


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def timsort(arr):
    return sorted(arr)


SIZES = [100, 1_000, 10_000, 50_000]
REPEATS = 5


def benchmark(size):
    data = [random.randint(0, 100_000) for _ in range(size)]

    t_insertion = timeit.timeit(
        lambda: insertion_sort(data.copy()),
        number=REPEATS,
    ) / REPEATS

    t_merge = timeit.timeit(
        lambda: merge_sort(data.copy()),
        number=REPEATS,
    ) / REPEATS

    t_timsort = timeit.timeit(
        lambda: timsort(data.copy()),
        number=REPEATS,
    ) / REPEATS

    return t_insertion, t_merge, t_timsort


def main():
    print(f"{'Розмір масиву':<16} {'Вставками (с)':<18} {'Злиттям (с)':<18} {'Timsort (с)':<18}")
    print("-" * 72)

    for size in SIZES:
        t_ins, t_merge, t_tim = benchmark(size)
        print(f"{size:<16} {t_ins:<18.6f} {t_merge:<18.6f} {t_tim:<18.6f}")



if __name__ == "__main__":
    main()
