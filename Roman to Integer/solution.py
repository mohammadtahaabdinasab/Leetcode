cases = [
    "III",        # 3
    "LVIII",      # 58
    "MCMXCIV",    # 1994
    "IX",         # 9
    "IV",         # 4
    "XL",         # 40
    "XC",         # 90
    "CD",         # 400
    "CM",         # 900
    "MMXXIV",     # 2024
    "XCIX",       # 99
    "CXL",        # 140
    "MCMXCIX",    # 1999
    "I",          # 1
    "MMMCMXCIX",  # 3999
]

outputs = [3, 58, 1994, 9, 4, 40, 90, 400, 900, 2024, 99, 140, 1999, 1, 3999]

def solution(number):
    _means = {
        "I" : 1,
        "V" : 5,
        "X" : 10,
        "L" : 50,
        "C" : 100,
        "D" : 500,
        "M" : 1000
    }

    output = 0
    skip = False
    for digit in range(0, len(number)):
        if skip:
            skip = False
            continue
        if (digit+1) < (len(number)):
            if _means.get(number[digit+1]) > _means.get(number[digit]):
                output += (_means.get(number[digit + 1]) - _means.get(number[digit]))
                skip = True
            else:
                output += _means.get(number[digit])
        else:
            output += _means.get(number[digit])
    
    return output



for c in range(len(cases)):
    assert solution(cases[c]) == outputs[c], f"Test Failed : {cases[c]}"

print('All test passed :D')


class Solution:
    def romanToInt(self, s: str) -> int:
        _means = {
            "I" : 1,
            "V" : 5,
            "X" : 10,
            "L" : 50,
            "C" : 100,
            "D" : 500,
            "M" : 1000
        }
    
        output = 0
        skip = False
        for digit in range(0, len(number)):
            if skip:
                skip = False
                continue
            if (digit+1) < (len(number)):
                if _means.get(number[digit+1]) > _means.get(number[digit]):
                    output += (_means.get(number[digit + 1]) - _means.get(number[digit]))
                    skip = True
                else:
                    output += _means.get(number[digit])
            else:
                output += _means.get(number[digit])
        return output
