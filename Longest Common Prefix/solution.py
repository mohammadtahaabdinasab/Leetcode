cases = [
    ["flower", "flow", "flight"],          # "fl"
    ["dog", "racecar", "car"],             # ""
    ["interspecies", "interstellar", "interstate"],  # "inters"
    ["throne", "throne"],                  # "throne"
    ["throne", "dungeon"],                 # ""
    ["", "b"],                             # ""
    ["a"],                                 # "a"
    ["ab", "a"],                           # "a"
    ["aa", "aa"],                          # "aa"
    ["flower", "flow", "flight", "fl"],    # "fl"
    ["prefix", "pre", "presentation"],     # "pre"
    ["c", "c"],                            # "c"
]

outputs = [
    "fl",
    "",
    "inters",
    "throne",
    "",
    "",
    "a",
    "a",
    "aa",
    "fl",
    "pre",
    "c"
]

from os.path import commonprefix

def solution(words):
    return commonprefix(words)


for c in range(len(cases)):
    assert solution(cases[c]) == outputs[c], f"Test Failed : {cases[c]}"

print('All test passed :D')