test_cases = [
    121,      # True
    -121,     # False
    10,       # False
    0,        # True
    7,        # True
    11,       # True
    100,      # False
    12321,    # True
    123321,   # True
    -101,     # False
    1001,     # True
    1000021,  # False
]

def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reversed_half = 0

        while x > reversed_half:
            last_digit = x % 10
            reversed_half = reversed_half * 10 + last_digit
            x //= 10

        return x == reversed_half or x == reversed_half // 10

for test in test_cases:
    print(isPalindrome(test))
    