# PROBLEM 1
# PART 1
def gcd(m, n):
    while n:
        m, n = n, m % n
    return m