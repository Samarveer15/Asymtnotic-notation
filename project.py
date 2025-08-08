def myfunction(n):
    for i in range(0, n+1):
        print("First loop")

    j = 1
    while(j<n+1):
        print("Second loop", j)
        j= j*2

    for i in range(1, 100):
        print("Third loop")

"""
calculate the time complexcity of the code

- The first for loop: `for i in range(0, n+1)` runs (n+1) times ⇒ **O(n)**
- The while loop: `while(j<n+1)` with `j = j*2` each iteration ⇒ runs log₂(n) times ⇒ **O(log n)**
- The last for loop: `for i in range(1, 100)` runs 99 times ⇒ **O(1)** (constant)

**Total time complexity:**  
O(n) + O(log n) + O(1) ⇒ **O(n)**
"""