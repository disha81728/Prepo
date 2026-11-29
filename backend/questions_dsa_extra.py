"""
questions_dsa_extra.py - Extended DSA, Backtracking, Tries, Shortest Paths,
Intervals, DP, Bit Manipulation, and Critical-Thinking Puzzles (34 questions)
"""

from __future__ import annotations
from typing import Any, Dict, List

EXTRA_DSA_LOGIC_QUESTIONS: List[Dict[str, Any]] = [
    {
        "id": "dsa_026",
        "title": "Merge Intervals",
        "category": "DSA",
        "sub_category": "Intervals",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Atlassian"],
        "concept_background": (
            "Sorting intervals by start time guarantees any overlapping intervals become adjacent. "
            "Then a single greedy sweep merges `curr[0] <= merged[-1][1]` by extending the end bound."
        ),
        "description": "Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge all overlapping intervals and return non-overlapping intervals covering all inputs.",
        "examples": [
            {"input": "intervals = [[1,3],[2,6],[8,10],[15,18]]", "output": "[[1,6],[8,10],[15,18]]"},
        ],
        "constraints": ["1 <= intervals.length <= 10^4"],
        "starter_code": "def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:\n    pass\n",
        "test_cases": [
            {"input": {"intervals": [[1, 3], [2, 6], [8, 10], [15, 18]]}, "expected": [[1, 6], [8, 10], [15, 18]]},
            {"input": {"intervals": [[1, 4], [4, 5]]}, "expected": [[1, 5]]},
        ],
        "hints": [
            "What happens if intervals aren't ordered? Try sorting by start time first.",
            "Compare each interval's start with the end of the last interval in your output list.",
            "If start <= res[-1][1]: res[-1][1] = max(res[-1][1], end); else res.append([start, end])."
        ],
        "solution_code": (
            "def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:\n"
            "    intervals.sort(key=lambda x: x[0])\n"
            "    merged = [intervals[0][:]]\n"
            "    for start, end in intervals[1:]:\n"
            "        if start <= merged[-1][1]:\n"
            "            merged[-1][1] = max(merged[-1][1], end)\n"
            "        else:\n"
            "            merged.append([start, end])\n"
            "    return merged\n"
        ),
        "solution_explanation": (
            "1. Sort intervals by start coordinate in O(n log n).\n"
            "2. Seed `merged` with a copy of the first interval.\n"
            "3. Merge whenever `start <= merged[-1][1]`, updating `end` with `max(...)`."
        ),
        "time_complexity": "O(n log n)",
        "space_complexity": "O(n)",
        "pattern": "Sorting + Interval Sweep",
        "tags": ["intervals", "sorting", "arrays"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_027",
        "title": "Product of Array Except Self",
        "category": "DSA",
        "sub_category": "Prefix & Suffix",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Microsoft", "Meta", "Apple"],
        "concept_background": (
            "Division fails when zeros appear and is often banned. Multiplying left-prefix products with right-suffix products at each index gives the exact answer in O(n) time and O(1) extra space."
        ),
        "description": "Given integer array `nums`, return `answer` where `answer[i]` equals the product of all elements except `nums[i]`, without using division in O(n) time.",
        "examples": [
            {"input": "nums = [1,2,3,4]", "output": "[24,12,8,6]"},
            {"input": "nums = [-1,1,0,-3,3]", "output": "[0,0,9,0,0]"},
        ],
        "constraints": ["2 <= nums.length <= 10^5", "Do not use division /"],
        "starter_code": "def product_except_self(nums: list[int]) -> list[int]:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [1, 2, 3, 4]}, "expected": [24, 12, 8, 6]},
            {"input": {"nums": [-1, 1, 0, -3, 3]}, "expected": [0, 0, 9, 0, 0]},
        ],
        "hints": [
            "Every answer[i] is (product of everything left of i) * (product of everything right of i).",
            "Do two passes over the output array: first fill left prefix products, then multiply by a running right suffix product.",
            "Pass 1: res[i] = prefix; prefix *= nums[i]. Pass 2 (right-to-left): res[i] *= suffix; suffix *= nums[i]."
        ],
        "solution_code": (
            "def product_except_self(nums: list[int]) -> list[int]:\n"
            "    n = len(nums)\n"
            "    res = [1] * n\n"
            "    prefix = 1\n"
            "    for i in range(n):\n"
            "        res[i] = prefix\n"
            "        prefix *= nums[i]\n"
            "    suffix = 1\n"
            "    for i in range(n - 1, -1, -1):\n"
            "        res[i] *= suffix\n"
            "        suffix *= nums[i]\n"
            "    return res\n"
        ),
        "solution_explanation": (
            "1. First pass puts the product of `nums[0..i-1]` into `res[i]`.\n"
            "2. Second reverse pass multiplies `res[i]` by the running product of `nums[i+1..n-1]`.\n"
            "3. Zeroes are handled naturally with no division."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1) extra",
        "pattern": "Prefix/Suffix Product",
        "tags": ["arrays", "prefix-sum"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_028",
        "title": "Rotate Image 90 Degrees Clockwise (In-Place)",
        "category": "DSA",
        "sub_category": "Matrix",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Microsoft", "Cisco"],
        "concept_background": (
            "Rotating a square matrix 90 degrees clockwise decomposes cleanly into two in-place linear-algebra steps: Transpose across the main diagonal, then reverse every row."
        ),
        "description": "Given an n x n 2D `matrix`, rotate it by 90 degrees clockwise in-place (return the modified matrix or mutate in-place).",
        "examples": [
            {"input": "matrix = [[1,2,3],[4,5,6],[7,8,9]]", "output": "[[7,4,1],[8,5,2],[9,6,3]]"},
        ],
        "constraints": ["In-place O(1) extra space"],
        "starter_code": "def rotate_matrix(matrix: list[list[int]]) -> list[list[int]]:\n    pass\n",
        "test_cases": [
            {"input": {"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]]}, "expected": [[7, 4, 1], [8, 5, 2], [9, 6, 3]]},
        ],
        "hints": [
            "Try transforming indices (r, c) -> (c, r) first. What simple step finishes the 90-degree rotation?",
            "Transpose (swap matrix[i][j] with matrix[j][i] for j > i), then reverse each row.",
            "Remember to swap only the upper triangle (j from i+1 to n-1) so you don't swap elements twice!"
        ],
        "solution_code": (
            "def rotate_matrix(matrix: list[list[int]]) -> list[list[int]]:\n"
            "    n = len(matrix)\n"
            "    for i in range(n):\n"
            "        for j in range(i + 1, n):\n"
            "            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]\n"
            "    for row in matrix:\n"
            "        row.reverse()\n"
            "    return matrix\n"
        ),
        "solution_explanation": (
            "1. Transpose mirrors `(i, j)` to `(j, i)`.\n"
            "2. Reversing every row mirrors `(j, i)` to `(j, n - 1 - i)`—exact 90° clockwise rotation in O(1) extra space."
        ),
        "time_complexity": "O(n^2)",
        "space_complexity": "O(1)",
        "pattern": "Matrix Transpose + Reverse",
        "tags": ["matrix", "arrays"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_029",
        "title": "Container With Most Water",
        "category": "DSA",
        "sub_category": "Two Pointers",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Meta", "Flipkart"],
        "concept_background": (
            "Area equals `min(height[l], height[r]) * (r - l)`. Shrinking width can only improve area if we move the shorter wall inward hoping to find a taller wall."
        ),
        "description": "Given integer array `height` of length n, find two lines that together with the x-axis form a container holding the most water.",
        "examples": [
            {"input": "height = [1,8,6,2,5,4,8,3,7]", "output": "49"},
        ],
        "constraints": ["2 <= n <= 10^5"],
        "starter_code": "def max_area(height: list[int]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"height": [1, 8, 6, 2, 5, 4, 8, 3, 7]}, "expected": 49},
            {"input": {"height": [1, 1]}, "expected": 1},
        ],
        "hints": [
            "Start with the widest container (left=0, right=n-1).",
            "Which pointer could possibly increase the area when moved inward?",
            "Always advance the pointer pointing to the shorter line."
        ],
        "solution_code": (
            "def max_area(height: list[int]) -> int:\n"
            "    l, r = 0, len(height) - 1\n"
            "    best = 0\n"
            "    while l < r:\n"
            "        area = min(height[l], height[r]) * (r - l)\n"
            "        best = max(best, area)\n"
            "        if height[l] < height[r]:\n"
            "            l += 1\n"
            "        else:\n"
            "            r -= 1\n"
            "    return best\n"
        ),
        "solution_explanation": (
            "1. Start at widest endpoints `l = 0, r = n - 1`.\n"
            "2. Moving the taller wall can never raise `min(h[l], h[r])` while width shrinks, so discard the shorter wall each step."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "Greedy Two Pointers",
        "tags": ["two-pointers", "greedy", "arrays"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_030",
        "title": "Merge Two Sorted Lists",
        "category": "DSA",
        "sub_category": "Linked Lists",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Amazon", "Microsoft", "TCS", "Adobe"],
        "concept_background": (
            "A dummy sentinel node eliminates special-case head initialization when stitching linked lists together, leaving clean pointer logic."
        ),
        "description": "Merge two sorted singly linked lists `list1` and `list2` and return the head of the merged sorted linked list.",
        "examples": [
            {"input": "list1 = [1,2,4], list2 = [1,3,4]", "output": "[1,1,2,3,4,4]"},
        ],
        "constraints": ["O(n + m) time, O(1) extra space"],
        "starter_code": "class ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef merge_two_lists(list1, list2):\n    pass\n",
        "test_cases": [],
        "hints": [
            "Use a dummy node so you don't need separate if/else code for the first node.",
            "Compare list1.val and list2.val, attach the smaller node to tail.next, and advance.",
            "After the loop, attach whichever list still has nodes left: tail.next = list1 or list2."
        ],
        "solution_code": (
            "def merge_two_lists(list1, list2):\n"
            "    dummy = tail = ListNode()\n"
            "    while list1 and list2:\n"
            "        if list1.val <= list2.val:\n"
            "            tail.next = list1\n"
            "            list1 = list1.next\n"
            "        else:\n"
            "            tail.next = list2\n"
            "            list2 = list2.next\n"
            "        tail = tail.next\n"
            "    tail.next = list1 or list2\n"
            "    return dummy.next\n"
        ),
        "solution_explanation": (
            "1. Create `dummy` node with `tail = dummy`.\n"
            "2. Greedily append the smaller head until one list finishes.\n"
            "3. Link the remaining tail and return `dummy.next`."
        ),
        "time_complexity": "O(n + m)",
        "space_complexity": "O(1)",
        "pattern": "Dummy Node Merge",
        "tags": ["linked-list", "two-pointers"],
        "xp_reward": 50,
    },
    {
        "id": "dsa_031",
        "title": "Generate All Subsets (Power Set - Backtracking)",
        "category": "DSA",
        "sub_category": "Recursion & Backtracking",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Meta", "Google", "Flipkart"],
        "concept_background": (
            "Backtracking builds partial choices along a decision tree (include vs exclude element i), appending a copy at leaves/nodes and undoing (`pop()`) on return."
        ),
        "description": "Given an integer array `nums` of unique elements, return all possible subsets (the power set) in any order.",
        "examples": [
            {"input": "nums = [1,2,3]", "output": "[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]"},
        ],
        "constraints": ["1 <= nums.length <= 10"],
        "starter_code": "def subsets(nums: list[int]) -> list[list[int]]:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [1, 2]}, "expected": [[], [1], [1, 2], [2]]},
            {"input": {"nums": [0]}, "expected": [[], [0]]},
        ],
        "hints": [
            "At each index, you have two choices: include nums[i] or skip it.",
            "Remember to append `path[:]` (a copy!) instead of `path` itself so later pops don't wipe saved subsets.",
            "def dfs(start): res.append(path[:]); for i in range(start, len(nums)): path.append(nums[i]); dfs(i+1); path.pop()."
        ],
        "solution_code": (
            "def subsets(nums: list[int]) -> list[list[int]]:\n"
            "    res, path = [], []\n"
            "    def backtrack(start: int):\n"
            "        res.append(path[:])\n"
            "        for i in range(start, len(nums)):\n"
            "            path.append(nums[i])\n"
            "            backtrack(i + 1)\n"
            "            path.pop()\n"
            "    backtrack(0)\n"
            "    return res\n"
        ),
        "solution_explanation": (
            "1. Every prefix along recursion is a valid subset, so record `path[:]` on entry.\n"
            "2. Loop `i` from `start` forward to avoid duplicate orderings.\n"
            "3. `path.pop()` restores state before trying the next branch."
        ),
        "time_complexity": "O(n * 2^n)",
        "space_complexity": "O(n) recursion stack",
        "pattern": "Backtracking (Include/Exclude)",
        "tags": ["backtracking", "recursion"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_032",
        "title": "Generate All Permutations (Backtracking)",
        "category": "DSA",
        "sub_category": "Recursion & Backtracking",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Microsoft", "Google", "Zoho"],
        "concept_background": (
            "Unlike subsets where order doesn't matter, permutations try every unused element at each position using a `used` boolean array or in-place swapping."
        ),
        "description": "Given an array `nums` of distinct integers, return all possible permutations.",
        "examples": [
            {"input": "nums = [1,2,3]", "output": "[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]"},
        ],
        "constraints": ["1 <= nums.length <= 6"],
        "starter_code": "def permute(nums: list[int]) -> list[list[int]]:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [1, 2]}, "expected": [[1, 2], [2, 1]]},
            {"input": {"nums": [0]}, "expected": [[0]]},
        ],
        "hints": [
            "At depth d, any element not yet placed in `path` can go next.",
            "Track a `used` boolean array of size n.",
            "When len(path) == len(nums), append path[:] and return; otherwise try each unused i, recurse, and unmark."
        ],
        "solution_code": (
            "def permute(nums: list[int]) -> list[list[int]]:\n"
            "    res, path = [], []\n"
            "    used = [False] * len(nums)\n"
            "    def backtrack():\n"
            "        if len(path) == len(nums):\n"
            "            res.append(path[:])\n"
            "            return\n"
            "        for i in range(len(nums)):\n"
            "            if used[i]:\n"
            "                continue\n"
            "            used[i] = True\n"
            "            path.append(nums[i])\n"
            "            backtrack()\n"
            "            path.pop()\n"
            "            used[i] = False\n"
            "    backtrack()\n"
            "    return res\n"
        ),
        "solution_explanation": (
            "1. Maintain `used[i]` to prevent picking the same element twice in one permutation.\n"
            "2. Once `len(path) == len(nums)`, save a shallow copy.\n"
            "3. Undo both `path.pop()` and `used[i] = False` on backtrack."
        ),
        "time_complexity": "O(n * n!)",
        "space_complexity": "O(n)",
        "pattern": "Backtracking Permutations",
        "tags": ["backtracking", "recursion"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_033",
        "title": "N-Queens Problem (Backtracking & Diagonal Hashing)",
        "category": "DSA",
        "sub_category": "Recursion & Backtracking",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Google", "Amazon", "Microsoft", "Adobe"],
        "concept_background": (
            "Placing one queen per row eliminates row conflicts automatically. Column `c`, main diagonal `r - c`, and anti-diagonal `r + c` conflicts can each be checked in O(1) with three sets."
        ),
        "description": "Given integer `n`, return the number of distinct ways to place `n` queens on an n x n chessboard so no two queens attack each other.",
        "examples": [
            {"input": "n = 4", "output": "2"},
            {"input": "n = 1", "output": "1"},
        ],
        "constraints": ["1 <= n <= 9"],
        "starter_code": "def total_n_queens(n: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"n": 4}, "expected": 2},
            {"input": {"n": 1}, "expected": 1},
            {"input": {"n": 8}, "expected": 92},
        ],
        "hints": [
            "Place exactly one queen in row 0, then row 1, ..., row n-1.",
            "Every cell on the same main diagonal shares `r - c`; every cell on the same anti-diagonal shares `r + c`.",
            "Track cols, diag1 (r-c), diag2 (r+c) sets. At row == n return 1."
        ],
        "solution_code": (
            "def total_n_queens(n: int) -> int:\n"
            "    cols, diag1, diag2 = set(), set(), set()\n"
            "    def dfs(r: int) -> int:\n"
            "        if r == n:\n"
            "            return 1\n"
            "        ways = 0\n"
            "        for c in range(n):\n"
            "            if c in cols or (r - c) in diag1 or (r + c) in diag2:\n"
            "                continue\n"
            "            cols.add(c); diag1.add(r - c); diag2.add(r + c)\n"
            "            ways += dfs(r + 1)\n"
            "            cols.remove(c); diag1.remove(r - c); diag2.remove(r + c)\n"
            "        return ways\n"
            "    return dfs(0)\n"
        ),
        "solution_explanation": (
            "1. Recurse row-by-row from `r = 0` to `n`.\n"
            "2. Check column and both diagonal invariants `(r - c)` and `(r + c)` in O(1).\n"
            "3. Backtrack by removing from all three sets after exploring row `r + 1`."
        ),
        "time_complexity": "O(n!)",
        "space_complexity": "O(n)",
        "pattern": "Constraint Backtracking",
        "tags": ["backtracking", "recursion"],
        "xp_reward": 200,
    },
    {
        "id": "dsa_034",
        "title": "Implement Trie (Prefix Tree)",
        "category": "DSA",
        "sub_category": "Trees & Tries",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Google", "Amazon", "Microsoft", "Atlassian"],
        "concept_background": (
            "A Trie stores strings character-by-character in tree edges so autocomplete/prefix queries (`startsWith`) run in O(word_length), independent of dictionary size."
        ),
        "description": "Implement a `Trie` class with `insert(word)`, `search(word)`, and `startsWith(prefix)` methods.",
        "examples": [
            {"input": 'insert("apple"); search("apple"); search("app"); startsWith("app")', "output": "True, False, True"},
        ],
        "constraints": ["Lowercase English letters"],
        "starter_code": (
            "class Trie:\n"
            "    def __init__(self):\n"
            "        pass\n\n"
            "    def insert(self, word: str) -> None:\n"
            "        pass\n\n"
            "    def search(self, word: str) -> bool:\n"
            "        pass\n\n"
            "    def startsWith(self, prefix: str) -> bool:\n"
            "        pass\n"
        ),
        "test_cases": [],
        "hints": [
            "Each Trie node holds a dictionary of child characters plus an `is_end` boolean flag.",
            "In Python, even nested dicts with a sentinel key like `'#'` work cleanly, or a dedicated TrieNode class.",
            "search() checks that every char exists AND node.is_end is True; startsWith() only checks every char exists."
        ],
        "solution_code": (
            "class TrieNode:\n"
            "    def __init__(self):\n"
            "        self.children = {}\n"
            "        self.is_end = False\n\n"
            "class Trie:\n"
            "    def __init__(self):\n"
            "        self.root = TrieNode()\n\n"
            "    def insert(self, word: str) -> None:\n"
            "        node = self.root\n"
            "        for ch in word:\n"
            "            if ch not in node.children:\n"
            "                node.children[ch] = TrieNode()\n"
            "            node = node.children[ch]\n"
            "        node.is_end = True\n\n"
            "    def _find(self, prefix: str):\n"
            "        node = self.root\n"
            "        for ch in prefix:\n"
            "            if ch not in node.children:\n"
            "                return None\n"
            "            node = node.children[ch]\n"
            "        return node\n\n"
            "    def search(self, word: str) -> bool:\n"
            "        node = self._find(word)\n"
            "        return bool(node and node.is_end)\n\n"
            "    def startsWith(self, prefix: str) -> bool:\n"
            "        return self._find(prefix) is not None\n"
        ),
        "solution_explanation": (
            "1. Share a helper `_find(prefix)` for both `search` and `startsWith`.\n"
            "2. `search` verifies `node.is_end` so `'app'` doesn't falsely match `'apple'`."
        ),
        "time_complexity": "O(L) per operation",
        "space_complexity": "O(total characters)",
        "pattern": "Prefix Tree (Trie)",
        "tags": ["trees", "tries", "strings"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_035",
        "title": "Lowest Common Ancestor of a Binary Tree",
        "category": "DSA",
        "sub_category": "Trees",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Meta", "Google", "Flipkart"],
        "concept_background": (
            "Post-order DFS searches left and right subtrees for p or q. The first node where BOTH sides return non-null (or one is root and the other lies below) is the LCA."
        ),
        "description": "Given a binary tree `root` and two nodes `p` and `q`, return their Lowest Common Ancestor (the deepest node that has both p and q as descendants).",
        "examples": [
            {"input": "root = [3,5,1,6,2,0,8], p = 5, q = 1", "output": "3"},
        ],
        "constraints": ["All node values unique; p and q exist in tree"],
        "starter_code": "def lowest_common_ancestor(root, p, q):\n    pass\n",
        "test_cases": [],
        "hints": [
            "If root is None or root == p or root == q, what can you immediately return?",
            "Recurse on root.left and root.right.",
            "If both left and right return non-null, root is the split point (LCA); otherwise return left or right."
        ],
        "solution_code": (
            "def lowest_common_ancestor(root, p, q):\n"
            "    if root is None or root is p or root is q:\n"
            "        return root\n"
            "    left = lowest_common_ancestor(root.left, p, q)\n"
            "    right = lowest_common_ancestor(root.right, p, q)\n"
            "    if left and right:\n"
            "        return root\n"
            "    return left or right\n"
        ),
        "solution_explanation": (
            "1. Base case returns `root` if we hit `None`, `p`, or `q`.\n"
            "2. If `p` and `q` come from different subtrees (`left and right`), `root` is their LCA.\n"
            "3. Otherwise bubble up whichever non-null subtree found them."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(h)",
        "pattern": "Post-Order Tree Recursion",
        "tags": ["trees", "dfs"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_036",
        "title": "Top K Frequent Elements",
        "category": "DSA",
        "sub_category": "Heaps & Bucket Sort",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Meta", "Google", "Uber"],
        "concept_background": (
            "Counting frequencies with Counter and pushing onto a size-k min-heap solves this in O(n log k), while Bucket Sort by frequency even reaches O(n) time."
        ),
        "description": "Given an integer array `nums` and integer `k`, return the `k` most frequent elements (sorted in decreasing frequency or any valid order).",
        "examples": [
            {"input": "nums = [1,1,1,2,2,3], k = 2", "output": "[1, 2]"},
        ],
        "constraints": ["Time complexity better than O(n log n)"],
        "starter_code": "from collections import Counter\nimport heapq\n\ndef top_k_frequent(nums: list[int], k: int) -> list[int]:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [1, 1, 1, 2, 2, 3], "k": 2}, "expected": [1, 2]},
            {"input": {"nums": [1], "k": 1}, "expected": [1]},
        ],
        "hints": [
            "First build a frequency map using collections.Counter(nums).",
            "Either maintain a min-heap of size k, or create frequency buckets [0..len(nums)].",
            "Bucket sort: buckets[freq].append(num), then scan buckets backwards from n down to 1 until k items collected."
        ],
        "solution_code": (
            "from collections import Counter\n\n"
            "def top_k_frequent(nums: list[int], k: int) -> list[int]:\n"
            "    counts = Counter(nums)\n"
            "    buckets = [[] for _ in range(len(nums) + 1)]\n"
            "    for num, freq in counts.items():\n"
            "        buckets[freq].append(num)\n"
            "    res = []\n"
            "    for freq in range(len(buckets) - 1, 0, -1):\n"
            "        for num in buckets[freq]:\n"
            "            res.append(num)\n"
            "            if len(res) == k:\n"
            "                return res\n"
            "    return res\n"
        ),
        "solution_explanation": (
            "1. Count frequencies in O(n).\n"
            "2. Index numbers into `buckets[freq]` (max frequency is `len(nums)`).\n"
            "3. Collect from highest frequency down until `k` elements are gathered -> true O(n) time."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(n)",
        "pattern": "Bucket Sort / Top-K Heap",
        "tags": ["heap", "hash-map", "arrays"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_037",
        "title": "Dijkstra's Shortest Path Algorithm",
        "category": "DSA",
        "sub_category": "Graphs",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Google", "Amazon", "Microsoft", "Uber"],
        "concept_background": (
            "For graphs with non-negative edge weights, Dijkstra greedily locks in the closest unvisited node using a Min-Heap, relaxing outgoing edges in O((V + E) log V)."
        ),
        "description": (
            "Given `n` nodes (0 to n-1), weighted directed edges `[u, v, w]` (w >= 0), and source `src`, "
            "return a list `dist` of shortest distances from `src` to every node (-1 if unreachable)."
        ),
        "examples": [
            {"input": "n = 4, edges = [[0,1,4],[0,2,1],[2,1,2],[1,3,1]], src = 0", "output": "[0, 3, 1, 4]"},
        ],
        "constraints": ["All edge weights w >= 0"],
        "starter_code": "import heapq\n\ndef dijkstra(n: int, edges: list[list[int]], src: int) -> list[int]:\n    pass\n",
        "test_cases": [
            {"input": {"n": 4, "edges": [[0, 1, 4], [0, 2, 1], [2, 1, 2], [1, 3, 1]], "src": 0}, "expected": [0, 3, 1, 4]},
        ],
        "hints": [
            "Why does plain BFS fail on weighted graphs? Because fewer edges doesn't mean smaller weight.",
            "Use a Min-Heap storing `(distance, node)` starting with `(0, src)`.",
            "Skip stale heap entries where `d > dist[u]`. Relax neighbor `v`: if `d + w < dist[v]`, update and push."
        ],
        "solution_code": (
            "import heapq\n\n"
            "def dijkstra(n: int, edges: list[list[int]], src: int) -> list[int]:\n"
            "    adj = [[] for _ in range(n)]\n"
            "    for u, v, w in edges:\n"
            "        adj[u].append((v, w))\n"
            "    INF = float('inf')\n"
            "    dist = [INF] * n\n"
            "    dist[src] = 0\n"
            "    pq = [(0, src)]\n"
            "    while pq:\n"
            "        d, u = heapq.heappop(pq)\n"
            "        if d > dist[u]:\n"
            "            continue\n"
            "        for v, w in adj[u]:\n"
            "            if d + w < dist[v]:\n"
            "                dist[v] = d + w\n"
            "                heapq.heappush(pq, (dist[v], v))\n"
            "    return [d if d != INF else -1 for d in dist]\n"
        ),
        "solution_explanation": (
            "1. Build adjacency list `(neighbor, weight)`.\n"
            "2. Pop minimum-distance node `(d, u)` from min-heap; ignore stale entries (`d > dist[u]`).\n"
            "3. Relax edges and replace remaining `inf` entries with `-1`."
        ),
        "time_complexity": "O((V + E) log V)",
        "space_complexity": "O(V + E)",
        "pattern": "Dijkstra Min-Heap",
        "tags": ["graphs", "heap", "shortest-path"],
        "xp_reward": 200,
    },
    {
        "id": "dsa_038",
        "title": "Union-Find (Disjoint Set Union) — Connected Components",
        "category": "DSA",
        "sub_category": "Graphs",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Google", "Amazon", "Meta", "LinkedIn"],
        "concept_background": (
            "Disjoint Set Union (DSU) with Path Compression and Union by Rank merges sets and checks connectivity in nearly O(1) amortized (inverse Ackermann time) — essential for Kruskal's MST and dynamic connectivity."
        ),
        "description": "Given `n` nodes (0 to n-1) and undirected `edges`, return the number of connected components using Union-Find.",
        "examples": [
            {"input": "n = 5, edges = [[0,1],[1,2],[3,4]]", "output": "2"},
        ],
        "constraints": ["Use path compression + union by rank"],
        "starter_code": "def count_components(n: int, edges: list[list[int]]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"n": 5, "edges": [[0, 1], [1, 2], [3, 4]]}, "expected": 2},
            {"input": {"n": 4, "edges": [[0, 1], [1, 2], [2, 3], [0, 3]]}, "expected": 1},
        ],
        "hints": [
            "Start with `components = n` and each node as its own parent.",
            "Whenever `union(u, v)` merges two previously disjoint roots, decrement `components` by 1.",
            "Path compression: `if parent[x] != x: parent[x] = find(parent[x])`."
        ],
        "solution_code": (
            "def count_components(n: int, edges: list[list[int]]) -> int:\n"
            "    parent = list(range(n))\n"
            "    rank = [1] * n\n"
            "    def find(x: int) -> int:\n"
            "        if parent[x] != x:\n"
            "            parent[x] = find(parent[x])\n"
            "        return parent[x]\n\n"
            "    components = n\n"
            "    for u, v in edges:\n"
            "        ru, rv = find(u), find(v)\n"
            "        if ru != rv:\n"
            "            if rank[ru] < rank[rv]:\n"
            "                ru, rv = rv, ru\n"
            "            parent[rv] = ru\n"
            "            rank[ru] += rank[rv]\n"
            "            components -= 1\n"
            "    return components\n"
        ),
        "solution_explanation": (
            "1. Initialize `n` singleton trees.\n"
            "2. `find` flattens paths on the way up.\n"
            "3. Each successful merge of distinct roots reduces `components` by 1."
        ),
        "time_complexity": "O(E * alpha(V))",
        "space_complexity": "O(V)",
        "pattern": "Disjoint Set Union (DSU)",
        "tags": ["graphs", "union-find"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_039",
        "title": "Longest Increasing Subsequence (LIS)",
        "category": "DSA",
        "sub_category": "Dynamic Programming",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Microsoft", "Atlassian"],
        "concept_background": (
            "Standard DP solves LIS in O(n^2), while Patience Sorting maintains `tails[len]` (smallest ending value of an increasing subsequence of length `len+1`) using `bisect_left` in O(n log n)."
        ),
        "description": "Given an integer array `nums`, return the length of the longest strictly increasing subsequence.",
        "examples": [
            {"input": "nums = [10,9,2,5,3,7,101,18]", "output": "4", "explanation": "[2,3,7,101] has length 4."},
        ],
        "constraints": ["1 <= nums.length <= 2500"],
        "starter_code": "import bisect\n\ndef length_of_lis(nums: list[int]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [10, 9, 2, 5, 3, 7, 101, 18]}, "expected": 4},
            {"input": {"nums": [7, 7, 7]}, "expected": 1},
        ],
        "hints": [
            "O(n^2) DP: dp[i] = 1 + max(dp[j]) for all j < i with nums[j] < nums[i].",
            "For O(n log n), maintain a sorted `tails` list where tails[k] is the smallest possible tail of a length k+1 subsequence.",
            "Use `idx = bisect.bisect_left(tails, num)`: append if idx == len(tails), else replace tails[idx] = num."
        ],
        "solution_code": (
            "import bisect\n\n"
            "def length_of_lis(nums: list[int]) -> int:\n"
            "    tails = []\n"
            "    for num in nums:\n"
            "        idx = bisect.bisect_left(tails, num)\n"
            "        if idx == len(tails):\n"
            "            tails.append(num)\n"
            "        else:\n"
            "            tails[idx] = num\n"
            "    return len(tails)\n"
        ),
        "solution_explanation": (
            "1. `tails` stays sorted because replacing an element with a smaller `num` keeps future extension easier.\n"
            "2. `bisect_left` handles strictly increasing order (duplicates replace existing slot rather than extending).\n"
            "3. `len(tails)` equals the LIS length."
        ),
        "time_complexity": "O(n log n)",
        "space_complexity": "O(n)",
        "pattern": "Binary Search + DP (Patience Sorting)",
        "tags": ["dynamic-programming", "binary-search"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_040",
        "title": "Edit Distance (Levenshtein Distance)",
        "category": "DSA",
        "sub_category": "Dynamic Programming",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "concept_background": (
            "2D String DP models three character edits (insert, delete, replace) between prefixes `word1[:i]` and `word2[:j]`, forming the basis of spellcheckers and DNA diffing."
        ),
        "description": "Given two strings `word1` and `word2`, return the minimum operations (insert, delete, or replace one character) to convert `word1` into `word2`.",
        "examples": [
            {"input": 'word1 = "horse", word2 = "ros"', "output": "3"},
        ],
        "constraints": ["0 <= len(word1), len(word2) <= 500"],
        "starter_code": "def min_distance(word1: str, word2: str) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"word1": "horse", "word2": "ros"}, "expected": 3},
            {"input": {"word1": "intention", "word2": "execution"}, "expected": 5},
        ],
        "hints": [
            "Base cases: converting empty string to length j takes j insertions; length i to empty takes i deletions.",
            "If word1[i-1] == word2[j-1], cost is 0 + dp[i-1][j-1].",
            "If different: 1 + min(dp[i-1][j] (delete), dp[i][j-1] (insert), dp[i-1][j-1] (replace))."
        ],
        "solution_code": (
            "def min_distance(word1: str, word2: str) -> int:\n"
            "    m, n = len(word1), len(word2)\n"
            "    dp = [[0] * (n + 1) for _ in range(m + 1)]\n"
            "    for i in range(m + 1): dp[i][0] = i\n"
            "    for j in range(n + 1): dp[0][j] = j\n"
            "    for i in range(1, m + 1):\n"
            "        for j in range(1, n + 1):\n"
            "            if word1[i - 1] == word2[j - 1]:\n"
            "                dp[i][j] = dp[i - 1][j - 1]\n"
            "            else:\n"
            "                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])\n"
            "    return dp[m][n]\n"
        ),
        "solution_explanation": (
            "1. Initialize first row/col with prefix lengths.\n"
            "2. Equal characters copy diagonal value; mismatches pick cheapest among delete, insert, or replace."
        ),
        "time_complexity": "O(m * n)",
        "space_complexity": "O(m * n)",
        "pattern": "2D String Edit DP",
        "tags": ["dynamic-programming", "strings"],
        "xp_reward": 200,
    },
    {
        "id": "dsa_041",
        "title": "House Robber (1D DP)",
        "category": "DSA",
        "sub_category": "Dynamic Programming",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Flipkart", "Cisco"],
        "concept_background": (
            "Non-adjacent selection DP asks at house i: rob it (`prev2 + nums[i]`) or skip it (`prev1`), running in O(1) space."
        ),
        "description": "Given array `nums` of money in each house, return the maximum amount you can rob without robbing two adjacent houses.",
        "examples": [
            {"input": "nums = [2,7,9,3,1]", "output": "12", "explanation": "2 + 9 + 1 = 12"},
        ],
        "constraints": ["1 <= nums.length <= 100"],
        "starter_code": "def rob(nums: list[int]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [1, 2, 3, 1]}, "expected": 4},
            {"input": {"nums": [2, 7, 9, 3, 1]}, "expected": 12},
        ],
        "hints": [
            "At each house i, you cannot take both house i and house i-1.",
            "Recurrence: best[i] = max(best[i-1], nums[i] + best[i-2]).",
            "Track just two variables prev2, prev1 = 0, 0."
        ],
        "solution_code": (
            "def rob(nums: list[int]) -> int:\n"
            "    prev2, prev1 = 0, 0\n"
            "    for money in nums:\n"
            "        prev2, prev1 = prev1, max(prev1, prev2 + money)\n"
            "    return prev1\n"
        ),
        "solution_explanation": (
            "1. Keep only last two DP states `prev2` and `prev1`.\n"
            "2. Either keep `prev1` (skip) or take `prev2 + money` (rob)."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "1D Non-Adjacent DP",
        "tags": ["dynamic-programming", "arrays"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_042",
        "title": "Activity Selection / Maximum Non-Overlapping Meetings",
        "category": "DSA",
        "sub_category": "Greedy",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Amazon", "Flipkart", "Microsoft", "TCS"],
        "concept_background": (
            "Greedy Interval Scheduling proves that always picking the meeting that ENDS earliest leaves the maximum remaining timeline for future meetings."
        ),
        "description": "Given meeting intervals `[start, end]`, return the maximum number of non-overlapping meetings one person can attend (next start >= prev end).",
        "examples": [
            {"input": "meetings = [[1,2],[3,4],[0,6],[5,7],[8,9],[5,9]]", "output": "4"},
        ],
        "constraints": ["Sort by end time"],
        "starter_code": "def max_meetings(meetings: list[list[int]]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"meetings": [[1, 2], [3, 4], [0, 6], [5, 7], [8, 9], [5, 9]]}, "expected": 4},
        ],
        "hints": [
            "Sorting by start time or duration fails! What greedy order leaves the most room afterwards?",
            "Sort meetings by their END time ascending.",
            "Keep `last_end = -inf`; whenever `start >= last_end`, count += 1 and update `last_end = end`."
        ],
        "solution_code": (
            "def max_meetings(meetings: list[list[int]]) -> int:\n"
            "    meetings.sort(key=lambda m: m[1])\n"
            "    count = 0\n"
            "    last_end = float('-inf')\n"
            "    for start, end in meetings:\n"
            "        if start >= last_end:\n"
            "            count += 1\n"
            "            last_end = end\n"
            "    return count\n"
        ),
        "solution_explanation": (
            "1. Sort by earliest finishing time (`m[1]`).\n"
            "2. Greedily accept each compatible meeting starting at or after `last_end`."
        ),
        "time_complexity": "O(n log n)",
        "space_complexity": "O(1)",
        "pattern": "Greedy Interval Scheduling",
        "tags": ["greedy", "intervals", "sorting"],
        "xp_reward": 50,
    },
    {
        "id": "dsa_043",
        "title": "Word Ladder (Shortest Transformation via BFS)",
        "category": "DSA",
        "sub_category": "Graphs",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Meta", "LinkedIn"],
        "concept_background": (
            "Each word is a graph node connected to words differing by 1 character. Unweighted shortest transformation length is naturally found via Breadth-First Search."
        ),
        "description": (
            "Given `beginWord`, `endWord`, and `wordList`, return the number of words in the shortest transformation sequence "
            "changing 1 letter per step (each step must be in `wordList`), or 0 if impossible."
        ),
        "examples": [
            {"input": 'beginWord="hit", endWord="cog", wordList=["hot","dot","dog","lot","log","cog"]', "output": "5"},
        ],
        "constraints": ["All words have equal length"],
        "starter_code": "from collections import deque\n\ndef ladder_length(beginWord: str, endWord: str, wordList: list[str]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"beginWord": "hit", "endWord": "cog", "wordList": ["hot", "dot", "dog", "lot", "log", "cog"]}, "expected": 5},
            {"input": {"beginWord": "hit", "endWord": "cog", "wordList": ["hot", "dot", "dog"]}, "expected": 0},
        ],
        "hints": [
            "Put wordList into a Python `set` for O(1) lookup (and immediately return 0 if endWord not in set).",
            "Use BFS starting at `(beginWord, 1)`.",
            "Try mutating each index i to `'a'..'z'`; when a new word is in word_set, remove it (visited!) and enqueue `(nxt, steps + 1)`."
        ],
        "solution_code": (
            "from collections import deque\n\n"
            "def ladder_length(beginWord: str, endWord: str, wordList: list[str]) -> int:\n"
            "    word_set = set(wordList)\n"
            "    if endWord not in word_set:\n"
            "        return 0\n"
            "    q = deque([(beginWord, 1)])\n"
            "    while q:\n"
            "        word, steps = q.popleft()\n"
            "        if word == endWord:\n"
            "            return steps\n"
            "        for i in range(len(word)):\n"
            "            for c in 'abcdefghijklmnopqrstuvwxyz':\n"
            "                nxt = word[:i] + c + word[i + 1:]\n"
            "                if nxt in word_set:\n"
            "                    word_set.remove(nxt)\n"
            "                    q.append((nxt, steps + 1))\n"
            "    return 0\n"
        ),
        "solution_explanation": (
            "1. Convert `wordList` to a `set`.\n"
            "2. Run BFS generating all single-letter neighbors (`26 * L` candidates per word).\n"
            "3. Deleting visited words from `word_set` prevents cycles."
        ),
        "time_complexity": "O(N * L * 26)",
        "space_complexity": "O(N * L)",
        "pattern": "Shortest Path BFS",
        "tags": ["graphs", "bfs", "strings"],
        "xp_reward": 200,
    },
    {
        "id": "dsa_044",
        "title": "Unique Paths in Grid (Grid DP)",
        "category": "DSA",
        "sub_category": "Dynamic Programming",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "concept_background": (
            "Moving only Right or Down means ways to reach `(r, c)` equals `ways(r-1, c) + ways(r, c-1)`. Space compresses down to a single 1D row of size `n`."
        ),
        "description": "A robot starts at top-left `(0, 0)` of an `m x n` grid and can only move Right or Down. Return total unique paths to bottom-right `(m-1, n-1)`.",
        "examples": [
            {"input": "m = 3, n = 7", "output": "28"},
            {"input": "m = 3, n = 2", "output": "3"},
        ],
        "constraints": ["1 <= m, n <= 100"],
        "starter_code": "def unique_paths(m: int, n: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"m": 3, "n": 7}, "expected": 28},
            {"input": {"m": 3, "n": 2}, "expected": 3},
        ],
        "hints": [
            "Every cell in the top row and left column has only 1 path.",
            "Every other cell sums paths from above and left.",
            "Use a 1D array `row = [1] * n`; for m-1 rows update `row[c] += row[c-1]`."
        ],
        "solution_code": (
            "def unique_paths(m: int, n: int) -> int:\n"
            "    row = [1] * n\n"
            "    for _ in range(1, m):\n"
            "        for c in range(1, n):\n"
            "            row[c] += row[c - 1]\n"
            "    return row[-1]\n"
        ),
        "solution_explanation": (
            "1. Start with `row = [1] * n` representing the top row.\n"
            "2. Each iteration updates `row[c]` in-place: old `row[c]` is top neighbor, `row[c-1]` is left neighbor."
        ),
        "time_complexity": "O(m * n)",
        "space_complexity": "O(n)",
        "pattern": "Grid DP",
        "tags": ["dynamic-programming", "matrix"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_045",
        "title": "Count Inversions (Modified Merge Sort)",
        "category": "DSA",
        "sub_category": "Sorting & Divide-and-Conquer",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Amazon", "Flipkart", "Microsoft", "Adobe"],
        "concept_background": (
            "An inversion is a pair `(i < j)` where `arr[i] > arr[j]`. During Merge Sort, whenever `right[j] < left[i]`, every remaining element `left[i:]` forms an inversion with `right[j]` in O(1)!"
        ),
        "description": "Given an integer array `nums`, return the total number of inversions (pairs `i < j` with `nums[i] > nums[j]`).",
        "examples": [
            {"input": "nums = [2, 4, 1, 3, 5]", "output": "3", "explanation": "(2,1), (4,1), (4,3)"},
        ],
        "constraints": ["Solve in O(n log n) time"],
        "starter_code": "def count_inversions(nums: list[int]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [2, 4, 1, 3, 5]}, "expected": 3},
            {"input": {"nums": [5, 4, 3, 2, 1]}, "expected": 10},
        ],
        "hints": [
            "Brute force nested loops take O(n^2). How does Merge Sort compare elements across halves?",
            "When merging two sorted halves `L` and `R`, if `R[j] < L[i]`, how many elements in `L` are greater than `R[j]`?",
            "Add `len(L) - i` to inversion count whenever taking from `R`."
        ],
        "solution_code": (
            "def count_inversions(nums: list[int]) -> int:\n"
            "    def sort_count(arr):\n"
            "        if len(arr) <= 1:\n"
            "            return arr, 0\n"
            "        mid = len(arr) // 2\n"
            "        L, c1 = sort_count(arr[:mid])\n"
            "        R, c2 = sort_count(arr[mid:])\n"
            "        merged, inv, i, j = [], c1 + c2, 0, 0\n"
            "        while i < len(L) and j < len(R):\n"
            "            if L[i] <= R[j]:\n"
            "                merged.append(L[i]); i += 1\n"
            "            else:\n"
            "                merged.append(R[j])\n"
            "                inv += len(L) - i\n"
            "                j += 1\n"
            "        merged.extend(L[i:]); merged.extend(R[j:])\n"
            "        return merged, inv\n"
            "    return sort_count(nums)[1]\n"
        ),
        "solution_explanation": (
            "1. Recursively split array in halves like Merge Sort.\n"
            "2. During merge, `R[j] < L[i]` implies `R[j]` is smaller than all remaining elements `L[i:]`, contributing `len(L) - i` inversions."
        ),
        "time_complexity": "O(n log n)",
        "space_complexity": "O(n)",
        "pattern": "Divide & Conquer (Merge Sort)",
        "tags": ["sorting", "arrays", "divide-and-conquer"],
        "xp_reward": 200,
    },
    {
        "id": "dsa_046",
        "title": "Find Median from Data Stream (Two Heaps)",
        "category": "DSA",
        "sub_category": "Heaps",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "concept_background": (
            "Splitting a stream into a Max-Heap (`small` lower half, negated in Python) and Min-Heap (`large` upper half) balanced within size 1 gives O(log n) inserts and O(1) median queries."
        ),
        "description": "Design `MedianFinder` supporting `addNum(num)` and `findMedian()` in O(log n) and O(1) respectively.",
        "examples": [
            {"input": "addNum(1); addNum(2); findMedian(); addNum(3); findMedian()", "output": "1.5, 2.0"},
        ],
        "constraints": ["Keep heap sizes balanced within 1"],
        "starter_code": (
            "import heapq\n\n"
            "class MedianFinder:\n"
            "    def __init__(self):\n"
            "        pass\n\n"
            "    def addNum(self, num: int) -> None:\n"
            "        pass\n\n"
            "    def findMedian(self) -> float:\n"
            "        pass\n"
        ),
        "test_cases": [],
        "hints": [
            "Python's heapq is a min-heap; negate values to simulate a max-heap for the smaller half.",
            "Maintain invariant: all elements in `small` <= all in `large`, and `len(small)` is equal to or 1 greater than `len(large)`.",
            "Push negated to small, pop small's max to large, then if len(large) > len(small) move large's min back."
        ],
        "solution_code": (
            "import heapq\n\n"
            "class MedianFinder:\n"
            "    def __init__(self):\n"
            "        self.small = []  # max-heap via negation\n"
            "        self.large = []  # min-heap\n\n"
            "    def addNum(self, num: int) -> None:\n"
            "        heapq.heappush(self.small, -num)\n"
            "        heapq.heappush(self.large, -heapq.heappop(self.small))\n"
            "        if len(self.large) > len(self.small):\n"
            "            heapq.heappush(self.small, -heapq.heappop(self.large))\n\n"
            "    def findMedian(self) -> float:\n"
            "        if len(self.small) > len(self.large):\n"
            "            return float(-self.small[0])\n"
            "        return (-self.small[0] + self.large[0]) / 2.0\n"
        ),
        "solution_explanation": (
            "1. Always route new item through `small` -> `large` to preserve ordering.\n"
            "2. Rebalance so `small` holds either `n/2` or `(n+1)/2` elements.\n"
            "3. Read heap tops directly in O(1) for `findMedian`."
        ),
        "time_complexity": "O(log n) add, O(1) median",
        "space_complexity": "O(n)",
        "pattern": "Two Heaps Balance",
        "tags": ["heap", "design"],
        "xp_reward": 200,
    },
    {
        "id": "dsa_047",
        "title": "Single Number (Bit Manipulation XOR)",
        "category": "DSA",
        "sub_category": "Bit Manipulation",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Amazon", "TCS", "Infosys", "Wipro"],
        "concept_background": (
            "XOR is commutative and associative with `a ^ a = 0` and `a ^ 0 = a`, so XORing every element wipes out pairs and isolates the unique number in O(1) space."
        ),
        "description": "Every element in `nums` appears twice except for one single element. Find and return that single one in O(n) time and O(1) space.",
        "examples": [
            {"input": "nums = [4,1,2,1,2]", "output": "4"},
        ],
        "constraints": ["O(1) extra space"],
        "starter_code": "def single_number(nums: list[int]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [4, 1, 2, 1, 2]}, "expected": 4},
            {"input": {"nums": [2, 2, 1]}, "expected": 1},
        ],
        "hints": [
            "What happens when you XOR any number with itself?",
            "Initialize ans = 0 and XOR every element into ans.",
            "Order doesn't matter because XOR is commutative."
        ],
        "solution_code": (
            "def single_number(nums: list[int]) -> int:\n"
            "    ans = 0\n"
            "    for num in nums:\n"
            "        ans ^= num\n"
            "    return ans\n"
        ),
        "solution_explanation": "All duplicate numbers cancel (`x ^ x = 0`), leaving only the unique number.",
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "Bitwise XOR",
        "tags": ["bit-manipulation", "arrays"],
        "xp_reward": 50,
    },

    # =========================================================================
    # MORE LOGIC, CONSTRAINT TRICKS, CODE TRACING & PUZZLES (17 more -> total 24)
    # =========================================================================
    {
        "id": "logic_008",
        "title": "Find the Duplicate Number (Read-Only Array, O(1) Space)",
        "category": "Logic",
        "sub_category": "Constraint Coding",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Microsoft", "Meta"],
        "concept_background": (
            "Treating values `nums[i]` in `[1..n]` as next-node pointers turns the array into a functional graph with a cycle at the duplicate number—solvable via Floyd's Tortoise & Hare in O(1) space without modifying the array!"
        ),
        "description": "Given read-only array `nums` of `n + 1` integers in `[1, n]` containing exactly one repeated number (possibly repeated 2+ times), return the duplicate in O(1) space without modifying `nums`.",
        "examples": [
            {"input": "nums = [1,3,4,2,2]", "output": "2"},
            {"input": "nums = [3,1,3,4,2]", "output": "3"},
        ],
        "constraints": ["Do not sort or modify nums", "O(1) extra space"],
        "starter_code": "def find_duplicate(nums: list[int]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [1, 3, 4, 2, 2]}, "expected": 2},
            {"input": {"nums": [3, 1, 3, 4, 2]}, "expected": 3},
        ],
        "hints": [
            "Why does sum formula fail? Because the duplicate might appear 3 or more times instead of just twice!",
            "Interpret `i -> nums[i]` as a linked list next pointer. Two indices pointing to the same value create a cycle entry!",
            "Phase 1: advance slow=nums[slow], fast=nums[nums[fast]] until equal. Phase 2: reset slow=0, advance both 1 step until equal."
        ],
        "solution_code": (
            "def find_duplicate(nums: list[int]) -> int:\n"
            "    slow = nums[0]\n"
            "    fast = nums[0]\n"
            "    while True:\n"
            "        slow = nums[slow]\n"
            "        fast = nums[nums[fast]]\n"
            "        if slow == fast:\n"
            "            break\n"
            "    slow = nums[0]\n"
            "    while slow != fast:\n"
            "        slow = nums[slow]\n"
            "        fast = nums[fast]\n"
            "    return slow\n"
        ),
        "solution_explanation": (
            "1. Phase 1 finds the intersection inside the cycle (`slow` vs `fast`).\n"
            "2. Phase 2 resets `slow` to `nums[0]` and walks both by 1 step; they meet at the cycle entrance (the duplicate value)."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "Floyd's Cycle Entry",
        "tags": ["linked-list", "two-pointers", "logic"],
        "xp_reward": 100,
    },
    {
        "id": "logic_009",
        "title": "Count Set Bits (Brian Kernighan's Algorithm)",
        "category": "Logic",
        "sub_category": "Bit Manipulation",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Qualcomm", "Amazon", "Cisco", "TCS"],
        "concept_background": (
            "Subtracting 1 flips the lowest set bit (1 -> 0) and all trailing zeros to 1s. Therefore `n & (n - 1)` clears the rightmost 1-bit in a single operation!"
        ),
        "description": "Given a non-negative integer `n`, return the number of `1` bits in its binary representation using `n & (n - 1)`.",
        "examples": [
            {"input": "n = 11 (binary 1011)", "output": "3"},
        ],
        "constraints": ["0 <= n <= 2^31 - 1"],
        "starter_code": "def count_bits(n: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"n": 11}, "expected": 3},
            {"input": {"n": 0}, "expected": 0},
            {"input": {"n": 16}, "expected": 1},
        ],
        "hints": [
            "Instead of shifting 32 times, can you loop only as many times as there are 1 bits?",
            "Evaluate `n &= (n - 1)` in each iteration.",
            "Count iterations until `n == 0`."
        ],
        "solution_code": (
            "def count_bits(n: int) -> int:\n"
            "    count = 0\n"
            "    while n:\n"
            "        n &= n - 1\n"
            "        count += 1\n"
            "    return count\n"
        ),
        "solution_explanation": "Each `n &= n - 1` drops the lowest set bit, running strictly in O(number of set bits).",
        "time_complexity": "O(k) set bits",
        "space_complexity": "O(1)",
        "pattern": "Bitwise Clearing",
        "tags": ["bit-manipulation", "logic"],
        "xp_reward": 50,
    },
    {
        "id": "logic_010",
        "title": "8 Coins Puzzle — Find the Heavy Coin",
        "category": "Logic",
        "sub_category": "Critical Thinking Puzzles",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["Microsoft", "Google", "Goldman Sachs", "Infosys"],
        "concept_background": (
            "A two-pan balance scale gives THREE outcomes (left heavy, right heavy, equal), meaning each weighing yields log2(3) information—so k weighings distinguish up to 3^k coins!"
        ),
        "description": "You have 8 identical-looking coins, one of which is slightly heavier. Using a two-pan balance scale, what is the minimum number of weighings needed to guarantee finding it?",
        "expected_keywords": ["2 weighings", "3", "3 vs 3", "2 left", "balanced", "heavier"],
        "hints": [
            "Splitting 4 vs 4 takes 3 weighings. Remember a balance scale gives 3 outcomes (left, right, or equal)!",
            "Weigh 3 coins vs 3 coins first, leaving 2 coins off the scale.",
            "If 3 vs 3 balances, weigh the leftover 2 coins (1 vs 1). If one group of 3 is heavier, weigh 1 vs 1 from that group!"
        ],
        "solution_code": "",
        "solution_explanation": (
            "Answer: **2 weighings**.\n"
            "1. **Weighing 1:** Place 3 coins on left pan, 3 on right pan, leaving 2 aside.\n"
            "2. **Case A (Equal):** Heavy coin is among the 2 aside -> weigh 1 vs 1 in Weighing 2.\n"
            "3. **Case B (One side heavier):** Take the 3 heavy coins, weigh 1 vs 1 (leave 1 aside). Either the heavier tilts or both balance meaning the 3rd is heavy!"
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Ternary Decision Tree (3^k)",
        "tags": ["puzzles", "logic", "critical-thinking"],
        "xp_reward": 100,
    },
    {
        "id": "logic_011",
        "title": "Poisoned Wine Bottles — Binary Encoding Puzzle",
        "category": "Logic",
        "sub_category": "Critical Thinking Puzzles",
        "difficulty": "Hard",
        "question_type": "theory",
        "companies": ["Google", "Amazon", "DE Shaw", "Tower Research"],
        "concept_background": (
            "When each tester produces a binary outcome (lives or dies after 24 hours), `k` testers can uniquely encode `2^k` states using binary bit positions!"
        ),
        "description": (
            "You have 1,000 wine bottles, exactly one of which is poisoned (poison kills in 24 hours). "
            "You have 24 hours and must find the poisoned bottle using the minimum number of testers. How many testers are needed and how?"
        ),
        "expected_keywords": ["10", "binary", "1024", "bit", "2^10", "label"],
        "hints": [
            "You only get ONE round (24 hours total), so each tester simply returns alive (0) or dead (1).",
            "How many binary digits (bits) are required to represent numbers 1 through 1000?",
            "2^10 = 1024 >= 1000 -> label bottles 1..1000 in 10-bit binary and let tester i sip every bottle whose i-th bit is 1!"
        ],
        "solution_code": "",
        "solution_explanation": (
            "Answer: **10 testers** (`2^10 = 1024 >= 1000`).\n"
            "1. Label bottles `0000000001` to `1111101000` in 10-bit binary.\n"
            "2. Give Tester `k` (0..9) a drop from every bottle whose `k`-th binary bit is `1`.\n"
            "3. After 24 hours, form a 10-bit number where bit `k = 1` if Tester `k` died, else `0`—that binary number directly gives the exact poisoned bottle ID!"
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Binary Bit Encoding",
        "tags": ["puzzles", "bit-manipulation", "logic"],
        "xp_reward": 200,
    },
    {
        "id": "logic_012",
        "title": "Water Jug Puzzle (3L & 5L to Measure 4L)",
        "category": "Logic",
        "sub_category": "Critical Thinking Puzzles",
        "difficulty": "Easy",
        "question_type": "theory",
        "companies": ["TCS", "Infosys", "Wipro", "Zoho"],
        "concept_background": (
            "Bézout's Identity guarantees you can measure any multiple of `gcd(a, b)` using jugs of size `a` and `b`. Since `gcd(3, 5) = 1`, 4L is reachable."
        ),
        "description": "You have an unmarked 3-liter jug, an unmarked 5-liter jug, and unlimited water. How do you measure exactly 4 liters?",
        "expected_keywords": ["fill 5", "pour into 3", "2 liters", "empty 3", "4 liters"],
        "hints": [
            "Filling 5L and pouring into 3L leaves 2L inside the 5L jug.",
            "Save that 2L inside the empty 3L jug.",
            "Fill 5L again and pour into the 3L jug (which already has 2L, so it only takes 1L) -> 5 - 1 = 4L left!"
        ],
        "solution_code": "",
        "solution_explanation": (
            "1. Fill 5L jug (5, 0) -> pour into 3L jug -> `(2, 3)`.\n"
            "2. Empty 3L jug `(2, 0)` -> pour 2L into 3L jug -> `(0, 2)`.\n"
            "3. Fill 5L jug `(5, 2)` -> pour 1L to top off 3L jug -> **4L remains in 5L jug** `(4, 3)`!"
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "State-Space / Bézout GCD",
        "tags": ["puzzles", "logic"],
        "xp_reward": 50,
    },
    {
        "id": "logic_013",
        "title": "Monty Hall Probability Paradox",
        "category": "Logic",
        "sub_category": "Probability & Critical Thinking",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["Goldman Sachs", "DE Shaw", "Google", "Amazon"],
        "concept_background": (
            "Because the host KNOWS where the prize is and intentionally opens an empty goat door, the initial 2/3 probability mass on the two unchosen doors concentrates entirely onto the single remaining unopened door."
        ),
        "description": "There are 3 doors: 1 hides a car, 2 hide goats. You pick Door 1. The host (who knows where the car is) opens Door 3 revealing a goat, and offers you to switch to Door 2. What is your chance of winning if you switch?",
        "options": [
            "A) 1/2 (50%) — switching makes no difference",
            "B) 2/3 (66.7%) — you should always switch",
            "C) 1/3 (33.3%) — staying is better",
            "D) 3/4 (75%)",
        ],
        "correct_option": "B) 2/3 (66.7%) — you should always switch",
        "hints": [
            "What was the chance your original Door 1 was WRONG at the start?",
            "2/3 of the time your first pick was a goat—meaning the car MUST be behind the only other closed door!",
            "Switching loses only when your initial 1/3 guess hit the car, and wins all 2/3 times it missed."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**B) 2/3 (66.7%)**. Your original pick has a 1/3 chance of being the car and a 2/3 chance of being a goat. "
            "Because the host deliberately removes a goat from the other two doors, switching wins whenever your first guess was a goat (2 out of 3 times)."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Conditional Probability",
        "tags": ["puzzles", "probability", "logic"],
        "xp_reward": 100,
    },
    {
        "id": "logic_014",
        "title": "Bug-Hunting: Binary Search Overflow & Infinite Loop",
        "category": "Logic",
        "sub_category": "Code Tracing & Debugging",
        "difficulty": "Medium",
        "question_type": "mcq",
        "companies": ["Google", "Microsoft", "Amazon", "Adobe"],
        "concept_background": (
            "Tracing boundary conditions (`left < right` vs `left <= right`, integer midpoint rounding, and pointer progress) catches subtle off-by-one infinite loops common in interviews."
        ),
        "description": (
            "Look at this buggy upper-bound binary search:\n\n"
            "```python\n"
            "while left < right:\n"
            "    mid = (left + right) // 2\n"
            "    if valid(mid):\n"
            "        left = mid\n"
            "    else:\n"
            "        right = mid - 1\n"
            "```\n\n"
            "On `left = 4, right = 5` when `valid(4)` is True, what goes wrong?"
        ),
        "options": [
            "A) IndexError out of bounds",
            "B) Infinite loop because mid stays 4 and left = mid never shrinks range",
            "C) Returns 5 instead of 4",
            "D) Skips element 5",
        ],
        "correct_option": "B) Infinite loop because mid stays 4 and left = mid never shrinks range",
        "hints": [
            "Trace `left = 4, right = 5`: what does `(4 + 5) // 2` evaluate to?",
            "`mid = 4`, and if `valid(4)` is True, `left = 4` leaves `[left, right]` stuck at `[4, 5]` forever!",
            "When setting `left = mid`, round `mid` UP: `mid = (left + right + 1) // 2`."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**B) Infinite loop**: `(4 + 5) // 2 = 4`. Setting `left = mid` keeps `left = 4, right = 5` forever. "
            "Fix by rounding midpoint up: `mid = (left + right + 1) // 2` whenever one branch assigns `left = mid`."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Boundary Dry-Run Tracing",
        "tags": ["binary-search", "debugging", "logic"],
        "xp_reward": 100,
    },
]
