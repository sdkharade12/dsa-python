from typing import List
from collections import defaultdict

def group_anagrams(strs: List[str]) -> List[List[str]]:
    res = defaultdict(list)

    for s in strs:
        count = [0] * 26 # a .... z

        for c in s:
            count[ord(c) - ord('a')] += 1

        res[tuple(count)].append(s)

    return list(res.values())

print(group_anagrams(["act","pots","tops","cat","stop","hat"]))
