# PART 1
# import sys
# print("Python version:", sys.version.split()[0])
# print("Hello, algorithms!")

# PART 4
# def find_max_v1(A):
#    max_val = 0
#    for x in A:
#        if x > max_val:
#            max_val = x
#    return max_val

#print("--OLD--")
#print(find_max_v1([4, 9, 2, 7]))
#print(find_max_v1([-5, -2, -9]))
#print(find_max_v1([5]))
#print(find_max_v1([3, 3, 3]))
#print(find_max_v1([4, 3, 2, 1]))
#print(find_max_v1([]))

#def find_max_v1_new(A):
#    try:
#        max_val = A[0]
#    except:
#        raise ValueError("needs at least one item!")
#    for x in A:
#        if x > max_val:
#            max_val = x
#    return max_val

#assert find_max_v1_new([4,9,2,7]) == 9
#assert find_max_v1_new([-5, -2, -9]) == -2
#assert find_max_v1_new([5]) == 5
#assert find_max_v1_new([3, 3, 3]) == 3
#assert find_max_v1_new([4,3,2,1]) == 4
#assert find_max_v1_new([]) == 0

# PART 5
import time

A = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

def linear_search(A, key):
    checks = 0
    for i in range(len(A)):
        checks += 1
        if A[i] == key:
            return i, checks
    return -1, checks

def binary_search(A, key):
    low, high = 0, len(A) - 1
    checks = 0
    while low <= high:
        mid = (low + high) // 2
        checks += 1
        if A[mid] == key:
            return mid, checks
        elif key < A[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1, checks

print(linear_search(A, 23))
print(binary_search(A, 23))

n = 1_000_000
A = list(range(n))

start = time.perf_counter()
linear_search(A, n)

linear_time = time.perf_counter() - start
start = time.perf_counter()
binary_search(A, n)

binary_time = time.perf_counter() - start

print(f"Linear: {linear_time:.6f} s")
print(f"Binary: {binary_time:.6f} s")
print(f"Binary search was about {linear_time / binary_time:,.0f} times faster")

    