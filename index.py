def recurrence():
    print("T(n) = T(n-1) + 1   ➝  O(n)")
    print("T(n) = T(n/2) + 1   ➝  O(log n)")
    print("T(n) = 2T(n/2) + n  ➝  O(n log n)")
    print("T(n) = T(n-1) + T(n-2) + 1  ➝  O(2^n)")

recurrence()
