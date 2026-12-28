cases = [
    "()",          # True
    "()[]{}",      # True
    "(]",          # False
    "([])",        # True
    "([)]",        # False
    "{[]}",        # True
    "(((",         # False
    ")))",         # False
    "{[()]}",      # True
    "{[(])}",      # False
    "",            # True 
    "(){",         # False
    "({})[]",      # True
    "([{}])",      # True
    "([)]{}",      # False
]

outputs = [
    True,
    True,
    False,
    True,
    False,
    True,
    False,
    False,
    True,
    False,
    True,
    False,
    True,
    True,
    False
]

def solution(s):
        if len(s) % 2 != 0:
            return False
        pairs = {'(': ')','{': '}','[': ']'}
        stack = []
        for char in s:
            if char in pairs:
                stack.append(pairs[char])
            else:
                if not stack or stack[-1] != char:
                    return False
                stack.pop()
        return len(stack) == 0

for c in range(len(cases)):
    assert solution(cases[c]) == outputs[c], f"Test Failed : {cases[c]}"

print('All test passed :D')