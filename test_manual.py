#!/usr/bin/env python3

from smarttimer import time_block, benchmark, measure, compare, TimingContext
import time

print("Testing smarttimer package...")

# Test 1: time_block
print("\n1. Testing time_block:")
with time_block("sleep test"):
    time.sleep(0.1)

# Test 2: benchmark decorator
print("\n2. Testing benchmark decorator:")
@benchmark
def slow_function():
    return sum(range(100000))

result = slow_function()
print(f"Result: {result}")

# Test 3: measure function
print("\n3. Testing measure:")
def quick_sum():
    return sum(range(1000))

result, elapsed = measure(quick_sum, repeats=3)
print(f"Result: {result}, Time: {elapsed:.6f}s")

# Test 4: compare functions
print("\n4. Testing compare:")
def method1():
    return sum(range(1000))

def method2():
    return sum(i for i in range(1000))

compare(method1, method2, repeats=5)

# Test 5: TimingContext
print("\n5. Testing TimingContext:")
with TimingContext() as timer:
    sum(range(10000))

print(f"Silent timing: {timer.elapsed:.6f}s")

print("\nAll manual tests completed!")