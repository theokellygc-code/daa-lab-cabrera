import sys
import time
import matplotlib.pyplot as plt

# PART 1
def factorial(n):
    if n == 0:  # base case
        return 1
    return n * factorial(n - 1)  # recursive case


def sum_list(A, n):
    if n == 0:  # base case
        return 0
    return A[n - 1] + sum_list(A, n - 1)


print("PART 1")
print(factorial(5))  # should print 120
print(sum_list([3, 1, 4, 1, 5], 5))  # should print 14

print(sys.getrecursionlimit())
try:
    factorial(5000)
except RecursionError as e:
    print("RecursionError:", e)


# PART 2
calls = 0


def factorial_count(n):
    global calls
    calls += 1
    if n == 0:
        return 1
    return n * factorial_count(n - 1)


print("\nPART 2")
for n in [10, 100, 500]:
    calls = 0  # reset before each run
    factorial_count(n)
    print(n, calls)


# PART 3
def bin_search(A, key, low, high, counter):
    counter[0] += 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if A[mid] == key:
        return mid
    elif key < A[mid]:
        return bin_search(A, key, low, mid - 1, counter)
    else:
        return bin_search(A, key, mid + 1, high, counter)


print("\nPART 3")
for n in [16, 1024, 1_048_576]:
    A = list(range(n))
    counter = [0]
    bin_search(A, n, 0, n - 1, counter)  # key = n is not in the list
    print(n, counter[0])


# PART 4
def top_heavy(n, work):  # T(n) = T(n/2) + n
    if n <= 1:
        return
    for _ in range(n):
        work[0] += 1
    top_heavy(n // 2, work)


def balanced(n, work):  # T(n) = 2T(n/2) + n
    if n <= 1:
        return
    for _ in range(n):
        work[0] += 1
    balanced(n // 2, work)
    balanced(n // 2, work)


def bottom_heavy(n, work):  # T(n) = 4T(n/2) + n
    if n <= 1:
        return
    for _ in range(n):
        work[0] += 1
    for _ in range(4):
        bottom_heavy(n // 2, work)


print("\nPART 4")
prev = None
for n in [256, 512, 1024, 2048]:
    row = []
    for f in [top_heavy, balanced, bottom_heavy]:
        work = [0]
        f(n, work)
        row.append(work[0])
    ratios = [round(r / p, 3) for r, p in zip(row, prev)] if prev else "-"
    print(n, row, "ratios:", ratios)
    prev = row


# PART 5
def fib(n, counter):
    counter[0] += 1
    if n <= 1:
        return n
    return fib(n - 1, counter) + fib(n - 2, counter)


def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


print("\nPART 5")
for n in [10, 20, 25, 30]:
    counter = [0]
    value = fib(n, counter)
    print(n, value, fib_loop(n), counter[0])


def time_it(func, *args):
    start = time.perf_counter()
    func(*args)
    return time.perf_counter() - start


print("fib(30) time:", time_it(fib, 30, [0]), "s")
print("fib_loop(30) time:", time_it(fib_loop, 30), "s")

ns = list(range(1, 31))
counts = []
for n in ns:
    counter = [0]
    fib(n, counter)
    counts.append(counter[0])

plt.plot(ns, counts, marker="o")
plt.yscale("log")
plt.xlabel("n")
plt.ylabel("Calls to fib (log scale)")
plt.title("Naive Fibonacci: lab03")
plt.grid(True, alpha=0.3)
plt.savefig("fib_calls.png", dpi=150)
plt.show()


# PART 6
def power_brute(a, n, m, counter):
    result = 1
    for _ in range(n):
        result = (result * a) % m
        counter[0] += 1
    return result


def power_fast(a, n, m, counter):
    if n == 0:
        return 1
    half = power_fast(a, n // 2, m, counter)
    result = (half * half) % m
    counter[0] += 1
    if n % 2 == 1:
        result = (result * a) % m
        counter[0] += 1
    return result


print("\nPART 6")
M = 1_000_000_007
for n in [10, 100, 1000, 1_000_000]:
    c1, c2 = [0], [0]
    r1 = power_brute(3, n, M, c1)
    r2 = power_fast(3, n, M, c2)
    print(n, r1 == r2, c1[0], c2[0])


# PART 7
def total(A):
    if not A:
        return 0
    return A[0] + total(A[1:])


print("\nPART 7")
print(total([3, 1, 4]))  # 8
try:
    print(total(list(range(2000))))
except RecursionError as e:
    print("RecursionError:", e)


def total_rec(A, i=0):
    if i == len(A):
        return 0
    return A[i] + total_rec(A, i + 1)


def total_loop(A):
    s = 0
    for x in A:
        s += x
    return s


print(total_rec([3, 1, 4]), total_loop([3, 1, 4]))  # 8 8
print(total_loop(list(range(2000))))  # 1999000