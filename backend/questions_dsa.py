"""
questions_dsa.py - DSA & Logic / Critical Thinking question bank (32 questions)
Every question includes concept_background, 3 progressive hints, solution_code,
solution_explanation, complexity, pattern, companies, and runnable test cases.
"""

from __future__ import annotations
from typing import Any, Dict, List

DSA_LOGIC_QUESTIONS: List[Dict[str, Any]] = [
    {
        "id": "dsa_001",
        "title": "Two Sum",
        "category": "DSA",
        "sub_category": "Arrays & Hashing",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "TCS"],
        "concept_background": (
            "Hash tables (Python dict) give O(1) average-case lookup by mapping values to buckets via a hash function. "
            "Instead of searching linearly for a complement in O(n) inside a loop, storing previously seen elements lets us check membership in constant time."
        ),
        "description": (
            "Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`.\n"
            "You may assume each input has exactly one solution, and you may not use the same element twice."
        ),
        "examples": [
            {"input": "nums = [2, 7, 11, 15], target = 9", "output": "[0, 1]", "explanation": "nums[0] + nums[1] == 9"},
            {"input": "nums = [3, 2, 4], target = 6", "output": "[1, 2]", "explanation": "nums[1] + nums[2] == 6"},
        ],
        "constraints": ["2 <= nums.length <= 10^4", "-10^9 <= nums[i] <= 10^9", "Only one valid answer exists"],
        "starter_code": "def two_sum(nums: list[int], target: int) -> list[int]:\n    # Return indices [i, j] such that nums[i] + nums[j] == target\n    pass\n",
        "test_cases": [
            {"input": {"nums": [2, 7, 11, 15], "target": 9}, "expected": [0, 1]},
            {"input": {"nums": [3, 2, 4], "target": 6}, "expected": [1, 2]},
            {"input": {"nums": [3, 3], "target": 6}, "expected": [0, 1]},
        ],
        "hints": [
            "For each element x, ask: what exact value would pair with x to reach target? How can you check if you already saw it without scanning backwards?",
            "Use a hash map (Python dict) mapping each seen number to its index so complement lookups take O(1) time.",
            "Loop with enumerate(nums): compute complement = target - num. If complement is in seen, return [seen[complement], i]; otherwise store seen[num] = i."
        ],
        "solution_code": (
            "def two_sum(nums: list[int], target: int) -> list[int]:\n"
            "    seen = {}  # value -> index\n"
            "    for i, num in enumerate(nums):\n"
            "        complement = target - num\n"
            "        if complement in seen:\n"
            "            return [seen[complement], i]\n"
            "        seen[num] = i\n"
            "    return []\n"
        ),
        "solution_explanation": (
            "1. Create an empty dictionary `seen` to remember each number's index.\n"
            "2. Iterate through `nums` with index `i` and value `num`.\n"
            "3. Compute `complement = target - num`. Checking `complement in seen` before inserting `num` prevents reusing the same element twice.\n"
            "4. Once found, return `[seen[complement], i]`."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(n)",
        "pattern": "Hash Map",
        "tags": ["arrays", "hash-map", "two-pointers"],
        "xp_reward": 50,
    },
    {
        "id": "dsa_002",
        "title": "Maximum Subarray (Kadane's Algorithm)",
        "category": "DSA",
        "sub_category": "Arrays",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Microsoft", "Flipkart", "Adobe"],
        "concept_background": (
            "Kadane's Algorithm uses local optimal choices (1D Dynamic Programming): at each index, the best subarray ending here is either "
            "starting fresh at the current element or extending the best subarray from the previous index."
        ),
        "description": (
            "Given an integer array `nums`, find the contiguous subarray (containing at least one number) "
            "which has the largest sum and return its sum."
        ),
        "examples": [
            {"input": "nums = [-2,1,-3,4,-1,2,1,-5,4]", "output": "6", "explanation": "Subarray [4,-1,2,1] has sum 6."},
            {"input": "nums = [-1,-2,-3]", "output": "-1", "explanation": "All negative: pick least negative element."},
        ],
        "constraints": ["1 <= nums.length <= 10^5", "-10^4 <= nums[i] <= 10^4"],
        "starter_code": "def max_subarray(nums: list[int]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [-2, 1, -3, 4, -1, 2, 1, -5, 4]}, "expected": 6},
            {"input": {"nums": [1]}, "expected": 1},
            {"input": {"nums": [-1, -2, -3]}, "expected": -1},
        ],
        "hints": [
            "If the running sum before the current element is negative, carrying it forward only hurts your sum.",
            "Apply Kadane's algorithm: maintain current_sum and best_sum in a single linear pass.",
            "Initialize current_sum = best_sum = nums[0]. For each num in nums[1:]: current_sum = max(num, current_sum + num); best_sum = max(best_sum, current_sum)."
        ],
        "solution_code": (
            "def max_subarray(nums: list[int]) -> int:\n"
            "    current_sum = best_sum = nums[0]\n"
            "    for num in nums[1:]:\n"
            "        current_sum = max(num, current_sum + num)\n"
            "        best_sum = max(best_sum, current_sum)\n"
            "    return best_sum\n"
        ),
        "solution_explanation": (
            "1. Initialize both `current_sum` and `best_sum` to `nums[0]` so all-negative arrays work properly.\n"
            "2. For each subsequent element, decide: start a new subarray at `num`, or extend `current_sum + num`.\n"
            "3. Update `best_sum` whenever `current_sum` beats it."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "Kadane's Algorithm",
        "tags": ["arrays", "dynamic-programming", "kadane"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_003",
        "title": "Longest Substring Without Repeating Characters",
        "category": "DSA",
        "sub_category": "Sliding Window",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Meta", "Goldman Sachs"],
        "concept_background": (
            "Sliding Window keeps a dynamic range [left, right] over a sequence. By expanding `right` and jumping `left` past duplicates using a map, "
            "each character is processed at most twice, avoiding O(n^2) re-scanning."
        ),
        "description": "Given a string `s`, find the length of the longest substring without repeating characters.",
        "examples": [
            {"input": 's = "abcabcbb"', "output": "3", "explanation": '"abc" has length 3.'},
            {"input": 's = "bbbbb"', "output": "1", "explanation": '"b" has length 1.'},
        ],
        "constraints": ["0 <= s.length <= 5 * 10^4"],
        "starter_code": "def length_of_longest_substring(s: str) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"s": "abcabcbb"}, "expected": 3},
            {"input": {"s": "bbbbb"}, "expected": 1},
            {"input": {"s": "pwwkew"}, "expected": 3},
            {"input": {"s": ""}, "expected": 0},
        ],
        "hints": [
            "Think of a window [left, right] where every character inside is unique.",
            "Use Sliding Window with a dictionary storing the last seen index of each character.",
            "If char is in last_seen and last_seen[char] >= left, jump left = last_seen[char] + 1. Update last_seen[char] = right and max_len = max(max_len, right - left + 1)."
        ],
        "solution_code": (
            "def length_of_longest_substring(s: str) -> int:\n"
            "    last_seen = {}\n"
            "    left = 0\n"
            "    best = 0\n"
            "    for right, ch in enumerate(s):\n"
            "        if ch in last_seen and last_seen[ch] >= left:\n"
            "            left = last_seen[ch] + 1\n"
            "        last_seen[ch] = right\n"
            "        best = max(best, right - left + 1)\n"
            "    return best\n"
        ),
        "solution_explanation": (
            "1. Track the most recent index of every character in `last_seen`.\n"
            "2. Expand `right` one character at a time.\n"
            "3. If `ch` already appeared inside the current window (`last_seen[ch] >= left`), move `left` right past that previous occurrence.\n"
            "4. Update `best` with the current window size `right - left + 1`."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(min(n, alphabet))",
        "pattern": "Sliding Window",
        "tags": ["strings", "sliding-window", "hash-map"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_004",
        "title": "Trapping Rain Water",
        "category": "DSA",
        "sub_category": "Two Pointers",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Microsoft", "Flipkart"],
        "concept_background": (
            "Water trapped at index i depends on min(max_left[i], max_right[i]) - height[i]. "
            "Two Pointers lets us compute this in O(1) space because whichever side has the smaller max boundary immediately determines the bottleneck."
        ),
        "description": (
            "Given `n` non-negative integers representing an elevation map where the width of each bar is 1, "
            "compute how much water it can trap after raining."
        ),
        "examples": [
            {"input": "height = [0,1,0,2,1,0,1,3,2,1,2,1]", "output": "6", "explanation": "6 units of rain water are trapped."},
            {"input": "height = [4,2,0,3,2,5]", "output": "9"},
        ],
        "constraints": ["1 <= height.length <= 2 * 10^4", "0 <= height[i] <= 10^5"],
        "starter_code": "def trap(height: list[int]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"height": [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]}, "expected": 6},
            {"input": {"height": [4, 2, 0, 3, 2, 5]}, "expected": 9},
        ],
        "hints": [
            "At any bar, water level stops at the shorter of the tallest walls to its left and right.",
            "Use Two Pointers (left, right) tracking left_max and right_max.",
            "While left < right: if left_max < right_max, advance left, update left_max, and add left_max - height[left]; else do the symmetric step on right."
        ],
        "solution_code": (
            "def trap(height: list[int]) -> int:\n"
            "    if not height:\n"
            "        return 0\n"
            "    left, right = 0, len(height) - 1\n"
            "    left_max, right_max = height[left], height[right]\n"
            "    water = 0\n"
            "    while left < right:\n"
            "        if left_max < right_max:\n"
            "            left += 1\n"
            "            left_max = max(left_max, height[left])\n"
            "            water += left_max - height[left]\n"
            "        else:\n"
            "            right -= 1\n"
            "            right_max = max(right_max, height[right])\n"
            "            water += right_max - height[right]\n"
            "    return water\n"
        ),
        "solution_explanation": (
            "1. Maintain pointers at both ends and record `left_max` and `right_max` seen so far.\n"
            "2. If `left_max < right_max`, the limiting wall on `left` is guaranteed to be `left_max` regardless of taller bars inside.\n"
            "3. Move the smaller side inward, update its max, and accumulate trapped water."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "Two Pointers",
        "tags": ["arrays", "two-pointers", "stack"],
        "xp_reward": 200,
    },
    {
        "id": "dsa_005",
        "title": "Subarray Sum Equals K",
        "category": "DSA",
        "sub_category": "Prefix Sum",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Meta", "Amazon", "Google", "Uber"],
        "concept_background": (
            "Prefix sums turn subarray sum queries into differences: sum(i..j) = prefix[j] - prefix[i-1]. "
            "Sliding window fails when negative numbers exist, so counting prefix frequencies in a hash map handles negatives cleanly."
        ),
        "description": "Given an array of integers `nums` and an integer `k`, return the total number of continuous subarrays whose sum equals `k`.",
        "examples": [
            {"input": "nums = [1,1,1], k = 2", "output": "2"},
            {"input": "nums = [1,2,3], k = 3", "output": "2"},
        ],
        "constraints": ["1 <= nums.length <= 2 * 10^4", "-1000 <= nums[i] <= 1000"],
        "starter_code": "def subarray_sum(nums: list[int], k: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [1, 1, 1], "k": 2}, "expected": 2},
            {"input": {"nums": [1, 2, 3], "k": 3}, "expected": 2},
            {"input": {"nums": [1, -1, 0], "k": 0}, "expected": 3},
        ],
        "hints": [
            "Why doesn't two-pointers work here? Because nums can contain negative numbers.",
            "Use Prefix Sum + Hash Map storing how many times each prefix sum has occurred.",
            "Start with prefix_counts = {0: 1}. For each num, curr += num, add prefix_counts.get(curr - k, 0) to ans, then increment prefix_counts[curr]."
        ],
        "solution_code": (
            "def subarray_sum(nums: list[int], k: int) -> int:\n"
            "    counts = {0: 1}\n"
            "    curr = 0\n"
            "    total = 0\n"
            "    for num in nums:\n"
            "        curr += num\n"
            "        total += counts.get(curr - k, 0)\n"
            "        counts[curr] = counts.get(curr, 0) + 1\n"
            "    return total\n"
        ),
        "solution_explanation": (
            "1. Seed `counts = {0: 1}` to count subarrays starting from index 0.\n"
            "2. As `curr` accumulates running sum, any previous prefix equal to `curr - k` marks a valid subarray ending here.\n"
            "3. Add its frequency to `total`, then record `curr`."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(n)",
        "pattern": "Prefix Sum + Hashing",
        "tags": ["arrays", "prefix-sum", "hash-map"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_006",
        "title": "Valid Anagram",
        "category": "DSA",
        "sub_category": "Strings",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["TCS", "Infosys", "Wipro", "Amazon"],
        "concept_background": (
            "Two strings are anagrams if and only if they contain the exact same frequency of every character. "
            "Comparing character frequency maps runs in O(n) time instead of O(n log n) sorting."
        ),
        "description": "Given two strings `s` and `t`, return True if `t` is an anagram of `s`, and False otherwise.",
        "examples": [
            {"input": 's = "anagram", t = "nagaram"', "output": "True"},
            {"input": 's = "rat", t = "car"', "output": "False"},
        ],
        "constraints": ["1 <= s.length, t.length <= 5 * 10^4"],
        "starter_code": "def is_anagram(s: str, t: str) -> bool:\n    pass\n",
        "test_cases": [
            {"input": {"s": "anagram", "t": "nagaram"}, "expected": True},
            {"input": {"s": "rat", "t": "car"}, "expected": False},
        ],
        "hints": [
            "First check if len(s) != len(t) for an early exit.",
            "Count character frequencies using a dictionary or array of size 26.",
            "Increment counts for s, decrement for t, and verify all values are 0."
        ],
        "solution_code": (
            "def is_anagram(s: str, t: str) -> bool:\n"
            "    if len(s) != len(t):\n"
            "        return False\n"
            "    freq = {}\n"
            "    for ch in s:\n"
            "        freq[ch] = freq.get(ch, 0) + 1\n"
            "    for ch in t:\n"
            "        if freq.get(ch, 0) == 0:\n"
            "            return False\n"
            "        freq[ch] -= 1\n"
            "    return True\n"
        ),
        "solution_explanation": (
            "1. If lengths differ, return False immediately.\n"
            "2. Build frequency counts from `s`.\n"
            "3. Decrement counts while scanning `t`; if any character isn't available, return False."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1) for fixed alphabet",
        "pattern": "Frequency Map",
        "tags": ["strings", "hash-map"],
        "xp_reward": 50,
    },
    {
        "id": "dsa_007",
        "title": "Valid Parentheses",
        "category": "DSA",
        "sub_category": "Stacks",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Microsoft", "TCS"],
        "concept_background": (
            "Stacks enforce Last-In-First-Out (LIFO) ordering, making them ideal for nested structures where the most recently opened bracket must close first."
        ),
        "description": "Given a string `s` containing only '(', ')', '{', '}', '[' and ']', determine if the input string is valid.",
        "examples": [
            {"input": 's = "()[]{}"', "output": "True"},
            {"input": 's = "([)]"', "output": "False"},
        ],
        "constraints": ["1 <= s.length <= 10^4"],
        "starter_code": "def is_valid(s: str) -> bool:\n    pass\n",
        "test_cases": [
            {"input": {"s": "()"}, "expected": True},
            {"input": {"s": "()[]{}"}, "expected": True},
            {"input": {"s": "(]"}, "expected": False},
            {"input": {"s": "([)]"}, "expected": False},
        ],
        "hints": [
            "Every closing bracket must match the latest unmatched opening bracket.",
            "Use a Stack (Python list) and a closing->opening dictionary.",
            "Push opening brackets; on closing bracket check stack is non-empty and stack.pop() matches pairs[ch]. Return len(stack) == 0."
        ],
        "solution_code": (
            "def is_valid(s: str) -> bool:\n"
            "    pairs = {')': '(', '}': '{', ']': '['}\n"
            "    stack = []\n"
            "    for ch in s:\n"
            "        if ch in pairs:\n"
            "            if not stack or stack.pop() != pairs[ch]:\n"
            "                return False\n"
            "        else:\n"
            "            stack.append(ch)\n"
            "    return len(stack) == 0\n"
        ),
        "solution_explanation": (
            "1. Map each closing bracket to its matching opening bracket.\n"
            "2. Push opening brackets onto `stack`.\n"
            "3. On a closing bracket, verify the stack top matches; finally ensure no unmatched openers remain."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(n)",
        "pattern": "Stack",
        "tags": ["stack", "strings"],
        "xp_reward": 50,
    },
    {
        "id": "dsa_008",
        "title": "Next Greater Element",
        "category": "DSA",
        "sub_category": "Stacks",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Flipkart", "Microsoft"],
        "concept_background": (
            "A Monotonic Decreasing Stack keeps indices whose next greater value hasn't been seen yet. "
            "Whenever a larger element arrives, it resolves all smaller waiting elements in amortized O(1) each."
        ),
        "description": (
            "Given an integer array `nums`, return an array `res` where `res[i]` is the first element to the right of `nums[i]` "
            "that is strictly greater than `nums[i]`, or -1 if none exists."
        ),
        "examples": [
            {"input": "nums = [2, 1, 2, 4, 3]", "output": "[4, 2, 4, -1, -1]"},
        ],
        "constraints": ["1 <= nums.length <= 10^5"],
        "starter_code": "def next_greater_elements(nums: list[int]) -> list[int]:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [2, 1, 2, 4, 3]}, "expected": [4, 2, 4, -1, -1]},
            {"input": {"nums": [5, 4, 3]}, "expected": [-1, -1, -1]},
        ],
        "hints": [
            "Brute force scans right for every element in O(n^2). How can we remember unresolved indices?",
            "Maintain a monotonic decreasing stack of indices.",
            "While stack and nums[i] > nums[stack[-1]]: idx = stack.pop(); res[idx] = nums[i]. Then stack.append(i)."
        ],
        "solution_code": (
            "def next_greater_elements(nums: list[int]) -> list[int]:\n"
            "    res = [-1] * len(nums)\n"
            "    stack = []  # indices waiting for a greater element\n"
            "    for i, val in enumerate(nums):\n"
            "        while stack and val > nums[stack[-1]]:\n"
            "            res[stack.pop()] = val\n"
            "        stack.append(i)\n"
            "    return res\n"
        ),
        "solution_explanation": (
            "1. Pre-fill `res` with `-1`.\n"
            "2. Keep indices in `stack` in decreasing value order.\n"
            "3. When a larger `val` appears, pop all smaller indices and assign `val` as their next greater element."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(n)",
        "pattern": "Monotonic Stack",
        "tags": ["stack", "monotonic-stack", "arrays"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_009",
        "title": "Implement Queue using Two Stacks",
        "category": "DSA",
        "sub_category": "Stacks & Queues",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Oracle", "TCS", "Goldman Sachs"],
        "concept_background": (
            "Reversing a LIFO stack twice restores FIFO order. By pouring from an input stack to an output stack lazily only when output is empty, "
            "every element moves at most once, giving amortized O(1) operations."
        ),
        "description": (
            "Implement a FIFO queue `MyQueue` using only two stacks (Python lists with append/pop). "
            "Support `push(x)`, `pop()`, `peek()`, and `empty()`."
        ),
        "examples": [
            {"input": "q.push(1); q.push(2); q.peek(); q.pop(); q.empty()", "output": "1, 1, False"},
        ],
        "constraints": ["Amortized O(1) time per operation"],
        "starter_code": (
            "class MyQueue:\n"
            "    def __init__(self):\n"
            "        pass\n\n"
            "    def push(self, x: int) -> None:\n"
            "        pass\n\n"
            "    def pop(self) -> int:\n"
            "        pass\n\n"
            "    def peek(self) -> int:\n"
            "        pass\n\n"
            "    def empty(self) -> bool:\n"
            "        pass\n"
        ),
        "test_cases": [],
        "hints": [
            "Keep one stack for incoming pushes and another stack for outgoing pops/peeks.",
            "Only transfer elements from in_stack to out_stack when out_stack becomes empty.",
            "push -> in_stack.append(x). peek/pop -> if not out_stack, pop all from in_stack into out_stack, then read/pop out_stack."
        ],
        "solution_code": (
            "class MyQueue:\n"
            "    def __init__(self):\n"
            "        self.in_stack = []\n"
            "        self.out_stack = []\n\n"
            "    def push(self, x: int) -> None:\n"
            "        self.in_stack.append(x)\n\n"
            "    def _shift(self) -> None:\n"
            "        if not self.out_stack:\n"
            "            while self.in_stack:\n"
            "                self.out_stack.append(self.in_stack.pop())\n\n"
            "    def pop(self) -> int:\n"
            "        self._shift()\n"
            "        return self.out_stack.pop()\n\n"
            "    def peek(self) -> int:\n"
            "        self._shift()\n"
            "        return self.out_stack[-1]\n\n"
            "    def empty(self) -> bool:\n"
            "        return not self.in_stack and not self.out_stack\n"
        ),
        "solution_explanation": (
            "1. `push` appends directly to `in_stack` in O(1).\n"
            "2. `_shift` moves elements to `out_stack` only when `out_stack` is empty, reversing order to FIFO.\n"
            "3. Each item enters and leaves `out_stack` at most once -> amortized O(1)."
        ),
        "time_complexity": "Amortized O(1)",
        "space_complexity": "O(n)",
        "pattern": "Two Stacks",
        "tags": ["stack", "queue", "design"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_010",
        "title": "Binary Search",
        "category": "DSA",
        "sub_category": "Binary Search",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Flipkart", "Infosys", "TCS", "Amazon"],
        "concept_background": (
            "Binary search exploits monotonic sorted order by eliminating half the search space every comparison, shrinking n elements to 1 in O(log n) steps."
        ),
        "description": "Given a sorted integer array `nums` and an integer `target`, return `target`'s index in O(log n) time, or -1 if not present.",
        "examples": [
            {"input": "nums = [-1,0,3,5,9,12], target = 9", "output": "4"},
            {"input": "nums = [-1,0,3,5,9,12], target = 2", "output": "-1"},
        ],
        "constraints": ["1 <= nums.length <= 10^4", "Unique sorted elements"],
        "starter_code": "def search(nums: list[int], target: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [-1, 0, 3, 5, 9, 12], "target": 9}, "expected": 4},
            {"input": {"nums": [-1, 0, 3, 5, 9, 12], "target": 2}, "expected": -1},
        ],
        "hints": [
            "Compare the middle element with target to discard half the array.",
            "Maintain inclusive bounds left = 0, right = len(nums) - 1 and loop while left <= right.",
            "mid = left + (right - left) // 2. Move left = mid + 1 if nums[mid] < target else right = mid - 1."
        ],
        "solution_code": (
            "def search(nums: list[int], target: int) -> int:\n"
            "    left, right = 0, len(nums) - 1\n"
            "    while left <= right:\n"
            "        mid = left + (right - left) // 2\n"
            "        if nums[mid] == target:\n"
            "            return mid\n"
            "        elif nums[mid] < target:\n"
            "            left = mid + 1\n"
            "        else:\n"
            "            right = mid - 1\n"
            "    return -1\n"
        ),
        "solution_explanation": (
            "1. Initialize inclusive search window `[left, right]`.\n"
            "2. Check `mid`; return immediately if equal.\n"
            "3. Shift `left` or `right` past `mid` so the loop always terminates."
        ),
        "time_complexity": "O(log n)",
        "space_complexity": "O(1)",
        "pattern": "Binary Search",
        "tags": ["binary-search", "arrays"],
        "xp_reward": 50,
    },
    {
        "id": "dsa_011",
        "title": "Search in Rotated Sorted Array",
        "category": "DSA",
        "sub_category": "Binary Search",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Microsoft", "Google", "Meta"],
        "concept_background": (
            "When a sorted array is rotated at a pivot and cut at `mid`, at least one of the two halves [left..mid] or [mid..right] "
            "is guaranteed to remain strictly sorted, allowing us to decide which half can contain the target."
        ),
        "description": (
            "An integer array `nums` sorted in ascending order (with distinct values) is rotated at an unknown pivot. "
            "Given `target`, return its index in O(log n) time, or -1 if not found."
        ),
        "examples": [
            {"input": "nums = [4,5,6,7,0,1,2], target = 0", "output": "4"},
            {"input": "nums = [4,5,6,7,0,1,2], target = 3", "output": "-1"},
        ],
        "constraints": ["1 <= nums.length <= 5000", "All values unique"],
        "starter_code": "def search_rotated(nums: list[int], target: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [4, 5, 6, 7, 0, 1, 2], "target": 0}, "expected": 4},
            {"input": {"nums": [4, 5, 6, 7, 0, 1, 2], "target": 3}, "expected": -1},
            {"input": {"nums": [1], "target": 1}, "expected": 0},
        ],
        "hints": [
            "Split at mid. Can both halves be unsorted at the same time?",
            "Check if nums[left] <= nums[mid] to identify which half is sorted.",
            "Once you know the sorted half, check if target lies inside its [min, max] bounds; if yes, search it, else take the other half."
        ],
        "solution_code": (
            "def search_rotated(nums: list[int], target: int) -> int:\n"
            "    left, right = 0, len(nums) - 1\n"
            "    while left <= right:\n"
            "        mid = (left + right) // 2\n"
            "        if nums[mid] == target:\n"
            "            return mid\n"
            "        if nums[left] <= nums[mid]:  # left half sorted\n"
            "            if nums[left] <= target < nums[mid]:\n"
            "                right = mid - 1\n"
            "            else:\n"
            "                left = mid + 1\n"
            "        else:  # right half sorted\n"
            "            if nums[mid] < target <= nums[right]:\n"
            "                left = mid + 1\n"
            "            else:\n"
            "                right = mid - 1\n"
            "    return -1\n"
        ),
        "solution_explanation": (
            "1. At each step, compare `nums[left]` and `nums[mid]` to find the sorted half.\n"
            "2. Check if `target` falls within that sorted half's endpoints.\n"
            "3. Discard the other half, preserving O(log n) runtime."
        ),
        "time_complexity": "O(log n)",
        "space_complexity": "O(1)",
        "pattern": "Modified Binary Search",
        "tags": ["binary-search", "arrays"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_012",
        "title": "Aggressive Cows (Binary Search on Answer)",
        "category": "DSA",
        "sub_category": "Binary Search",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Flipkart", "Atlassian"],
        "concept_background": (
            "Binary Search on Answer works when a feasibility predicate `can_place(dist)` is monotonic: "
            "if we can space cows at distance d, we can also space them at any smaller distance <= d."
        ),
        "description": (
            "Given sorted or unsorted stall positions `stalls` and `cows` count `k`, "
            "assign `k` cows to stalls such that the minimum distance between any two cows is maximized. Return that largest minimum distance."
        ),
        "examples": [
            {"input": "stalls = [1, 2, 8, 4, 9], k = 3", "output": "3", "explanation": "Place cows at 1, 4, 8 (min gap 3)."},
        ],
        "constraints": ["2 <= k <= len(stalls) <= 10^5"],
        "starter_code": "def aggressive_cows(stalls: list[int], k: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"stalls": [1, 2, 8, 4, 9], "k": 3}, "expected": 3},
            {"input": {"stalls": [10, 1, 2, 7, 5], "k": 3}, "expected": 4},
        ],
        "hints": [
            "Sort stalls first. Given a target distance d, how fast can you check if k cows fit?",
            "Binary search on the answer d in range [1, max(stalls) - min(stalls)].",
            "Greedily place first cow at stalls[0], next cow whenever stall - last >= d. If >= k cows placed, try larger d."
        ],
        "solution_code": (
            "def aggressive_cows(stalls: list[int], k: int) -> int:\n"
            "    stalls.sort()\n"
            "    def can_place(dist: int) -> bool:\n"
            "        count, last = 1, stalls[0]\n"
            "        for pos in stalls[1:]:\n"
            "            if pos - last >= dist:\n"
            "                count += 1\n"
            "                last = pos\n"
            "                if count >= k:\n"
            "                    return True\n"
            "        return False\n\n"
            "    low, high = 1, stalls[-1] - stalls[0]\n"
            "    ans = 1\n"
            "    while low <= high:\n"
            "        mid = (low + high) // 2\n"
            "        if can_place(mid):\n"
            "            ans = mid\n"
            "            low = mid + 1\n"
            "        else:\n"
            "            high = mid - 1\n"
            "    return ans\n"
        ),
        "solution_explanation": (
            "1. Sort stall positions in O(n log n).\n"
            "2. Binary search candidate minimum distances `mid`.\n"
            "3. Greedily verify feasibility in O(n); if feasible, push `low = mid + 1` to maximize distance."
        ),
        "time_complexity": "O(n log(max - min))",
        "space_complexity": "O(1)",
        "pattern": "Binary Search on Answer",
        "tags": ["binary-search", "greedy", "arrays"],
        "xp_reward": 200,
    },
    {
        "id": "dsa_013",
        "title": "Reverse a Linked List",
        "category": "DSA",
        "sub_category": "Linked Lists",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Amazon", "Microsoft", "TCS", "Infosys"],
        "concept_background": (
            "Reversing a singly linked list in-place requires flipping each node's `next` pointer to its predecessor "
            "while saving `next_node` before overwriting so we don't lose the rest of the chain."
        ),
        "description": "Given the `head` of a singly linked list, reverse the list and return the new head.",
        "examples": [
            {"input": "head = [1,2,3,4,5]", "output": "[5,4,3,2,1]"},
        ],
        "constraints": ["0 <= nodes <= 5000", "Solve in O(1) extra space"],
        "starter_code": (
            "class ListNode:\n"
            "    def __init__(self, val=0, next=None):\n"
            "        self.val = val\n"
            "        self.next = next\n\n"
            "def reverse_list(head):\n"
            "    pass\n"
        ),
        "test_cases": [],
        "hints": [
            "You need three pointers so reversing a link doesn't break access to the remaining nodes.",
            "Maintain prev = None, curr = head.",
            "Inside loop while curr: nxt = curr.next; curr.next = prev; prev = curr; curr = nxt. Return prev."
        ],
        "solution_code": (
            "def reverse_list(head):\n"
            "    prev, curr = None, head\n"
            "    while curr:\n"
            "        nxt = curr.next\n"
            "        curr.next = prev\n"
            "        prev = curr\n"
            "        curr = nxt\n"
            "    return prev\n"
        ),
        "solution_explanation": (
            "1. Start `prev = None` and `curr = head`.\n"
            "2. Save `curr.next`, redirect `curr.next` to `prev`, then advance `prev` and `curr` one step forward.\n"
            "3. When `curr` hits None, `prev` points to the new head."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "In-Place Pointer Reversal",
        "tags": ["linked-list", "pointers"],
        "xp_reward": 50,
    },
    {
        "id": "dsa_014",
        "title": "Linked List Cycle Detection (Floyd's Algorithm)",
        "category": "DSA",
        "sub_category": "Linked Lists",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Meta", "Oracle"],
        "concept_background": (
            "Floyd's Tortoise and Hare algorithm uses two pointers moving at speeds 1 and 2. "
            "If a cycle exists, the fast pointer laps the slow pointer inside the loop; otherwise fast reaches None."
        ),
        "description": "Given `head`, determine if the linked list has a cycle in O(1) space. Return True or False.",
        "examples": [
            {"input": "head = [3,2,0,-4] (tail connects to index 1)", "output": "True"},
            {"input": "head = [1] (no cycle)", "output": "False"},
        ],
        "constraints": ["Solve in O(1) extra memory"],
        "starter_code": "def has_cycle(head) -> bool:\n    pass\n",
        "test_cases": [],
        "hints": [
            "A visited set uses O(n) space. How can two runners tell if a track is circular?",
            "Use slow and fast pointers (1 step vs 2 steps).",
            "While fast and fast.next: move slow = slow.next, fast = fast.next.next. If slow == fast, return True."
        ],
        "solution_code": (
            "def has_cycle(head) -> bool:\n"
            "    slow = fast = head\n"
            "    while fast and fast.next:\n"
            "        slow = slow.next\n"
            "        fast = fast.next.next\n"
            "        if slow is fast:\n"
            "            return True\n"
            "    return False\n"
        ),
        "solution_explanation": (
            "1. Both pointers start at `head`.\n"
            "2. In each iteration, `fast` closes any gap inside a cycle by 1 step.\n"
            "3. Either `fast` meets `slow` (cycle) or reaches the tail `None` (acyclic)."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "Fast & Slow Pointers",
        "tags": ["linked-list", "two-pointers", "floyd"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_015",
        "title": "Binary Tree Level Order Traversal",
        "category": "DSA",
        "sub_category": "Trees",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Microsoft", "Meta", "Flipkart"],
        "concept_background": (
            "Breadth-First Search (BFS) with a FIFO queue visits nodes level by level. "
            "Capturing `len(queue)` before iterating isolates all nodes belonging to the current depth."
        ),
        "description": "Given the `root` of a binary tree, return the level order traversal of its nodes' values (as a list of lists, left to right).",
        "examples": [
            {"input": "root = [3,9,20,null,null,15,7]", "output": "[[3],[9,20],[15,7]]"},
        ],
        "constraints": ["0 <= nodes <= 2000"],
        "starter_code": "from collections import deque\n\ndef level_order(root) -> list[list[int]]:\n    pass\n",
        "test_cases": [],
        "hints": [
            "DFS visits depth-first; which data structure visits breadth-first?",
            "Use collections.deque for O(1) popleft().",
            "While queue: take level_size = len(queue), pop level_size items, append values to level list, enqueue non-null children."
        ],
        "solution_code": (
            "from collections import deque\n\n"
            "def level_order(root) -> list[list[int]]:\n"
            "    if not root:\n"
            "        return []\n"
            "    res = []\n"
            "    q = deque([root])\n"
            "    while q:\n"
            "        level = []\n"
            "        for _ in range(len(q)):\n"
            "            node = q.popleft()\n"
            "            level.append(node.val)\n"
            "            if node.left:\n"
            "                q.append(node.left)\n"
            "            if node.right:\n"
            "                q.append(node.right)\n"
            "        res.append(level)\n"
            "    return res\n"
        ),
        "solution_explanation": (
            "1. Guard against empty tree (`root is None`).\n"
            "2. Seed `deque` with `root`.\n"
            "3. On each outer loop iteration, process exactly `len(q)` nodes to separate levels cleanly."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(n)",
        "pattern": "Tree BFS",
        "tags": ["trees", "bfs", "queue"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_016",
        "title": "Validate Binary Search Tree",
        "category": "DSA",
        "sub_category": "Trees",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Microsoft", "Bloomberg"],
        "concept_background": (
            "Checking only `node.left.val < node.val < node.right.val` is a classic trap! Every node in the left subtree must be strictly less "
            "than ALL ancestors above it—achieved by passing valid `(low, high)` bounds down recursion."
        ),
        "description": "Given the `root` of a binary tree, determine if it is a valid Binary Search Tree (BST).",
        "examples": [
            {"input": "root = [5,1,4,null,null,3,6]", "output": "False", "explanation": "3 is in right subtree of 5 yet < 5."},
        ],
        "constraints": ["1 <= nodes <= 10^4"],
        "starter_code": "def is_valid_bst(root) -> bool:\n    pass\n",
        "test_cases": [],
        "hints": [
            "Why isn't comparing a node only with its immediate left/right child enough?",
            "Pass (low, high) range constraints down DFS, or check if inorder traversal is strictly increasing.",
            "helper(node, low, high): return low < node.val < high and helper(node.left, low, node.val) and helper(node.right, node.val, high)."
        ],
        "solution_code": (
            "def is_valid_bst(root) -> bool:\n"
            "    def validate(node, low, high):\n"
            "        if not node:\n"
            "            return True\n"
            "        if not (low < node.val < high):\n"
            "            return False\n"
            "        return validate(node.left, low, node.val) and validate(node.right, node.val, high)\n"
            "    return validate(root, float('-inf'), float('inf'))\n"
        ),
        "solution_explanation": (
            "1. Start with range `(-inf, +inf)` at the root.\n"
            "2. Moving left tightens the upper bound to `node.val`; moving right tightens the lower bound to `node.val`.\n"
            "3. Every node must strictly fall inside `(low, high)`."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(h) recursion stack",
        "pattern": "DFS Range Validation",
        "tags": ["trees", "bst", "dfs"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_017",
        "title": "Diameter of Binary Tree",
        "category": "DSA",
        "sub_category": "Trees",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Meta", "Amazon", "Google"],
        "concept_background": (
            "The longest path through a node equals `left_height + right_height`, even if that longest path doesn't pass through the overall root. "
            "Computing heights bottom-up lets us update the global diameter in a single DFS."
        ),
        "description": "Given the `root` of a binary tree, return the length (number of edges) of the diameter—the longest path between any two nodes.",
        "examples": [
            {"input": "root = [1,2,3,4,5]", "output": "3", "explanation": "Path [4,2,1,3] or [5,2,1,3] has 3 edges."},
        ],
        "constraints": ["1 <= nodes <= 10^4"],
        "starter_code": "def diameter_of_binary_tree(root) -> int:\n    pass\n",
        "test_cases": [],
        "hints": [
            "At any node, what is the longest path that turns at that node?",
            "Return height from DFS while updating a nonlocal best_diameter = max(best_diameter, left_h + right_h).",
            "For null node return 0; otherwise return 1 + max(left_h, right_h)."
        ],
        "solution_code": (
            "def diameter_of_binary_tree(root) -> int:\n"
            "    diameter = 0\n"
            "    def height(node):\n"
            "        nonlocal diameter\n"
            "        if not node:\n"
            "            return 0\n"
            "        lh = height(node.left)\n"
            "        rh = height(node.right)\n"
            "        diameter = max(diameter, lh + rh)\n"
            "        return 1 + max(lh, rh)\n"
            "    height(root)\n"
            "    return diameter\n"
        ),
        "solution_explanation": (
            "1. Compute subtree heights recursively.\n"
            "2. At each node, `lh + rh` represents the longest path passing through that node.\n"
            "3. Keep updating `diameter` while returning `1 + max(lh, rh)` to the parent."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(h)",
        "pattern": "Tree Post-Order DFS",
        "tags": ["trees", "dfs"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_018",
        "title": "Number of Islands",
        "category": "DSA",
        "sub_category": "Graphs",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Microsoft", "Meta"],
        "concept_background": (
            "A 2D grid is an implicit graph where each land cell connects to 4 neighbors. "
            "Each connected component of '1's is an island—DFS/BFS sinks visited land so it isn't counted twice."
        ),
        "description": "Given an m x n 2D grid of '1's (land) and '0's (water), return the number of islands.",
        "examples": [
            {"input": 'grid = [["1","1","0"],["1","1","0"],["0","0","1"]]', "output": "2"},
        ],
        "constraints": ["1 <= m, n <= 300"],
        "starter_code": "def num_islands(grid: list[list[str]]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"grid": [["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]}, "expected": 3},
        ],
        "hints": [
            "When you find a '1', how do you mark the whole connected island so it isn't recounted?",
            "Run DFS or BFS over 4-directional neighbors whenever you hit '1', turning visited cells to '0'.",
            "Iterate every cell (r, c): if grid[r][c] == '1', increment islands and flood-fill its neighbors."
        ],
        "solution_code": (
            "def num_islands(grid: list[list[str]]) -> int:\n"
            "    if not grid:\n"
            "        return 0\n"
            "    rows, cols = len(grid), len(grid[0])\n"
            "    def dfs(r, c):\n"
            "        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':\n"
            "            return\n"
            "        grid[r][c] = '0'\n"
            "        dfs(r + 1, c); dfs(r - 1, c); dfs(r, c + 1); dfs(r, c - 1)\n"
            "    islands = 0\n"
            "    for r in range(rows):\n"
            "        for c in range(cols):\n"
            "            if grid[r][c] == '1':\n"
            "                islands += 1\n"
            "                dfs(r, c)\n"
            "    return islands\n"
        ),
        "solution_explanation": (
            "1. Scan every grid cell.\n"
            "2. Whenever `'1'` is encountered, increment `islands` and run DFS to mark the entire connected landmass `'0'`.\n"
            "3. Each cell is visited at most once -> O(m * n)."
        ),
        "time_complexity": "O(m * n)",
        "space_complexity": "O(m * n)",
        "pattern": "Grid DFS / Connected Components",
        "tags": ["graphs", "dfs", "matrix"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_019",
        "title": "Course Schedule (Cycle Detection / Topological Sort)",
        "category": "DSA",
        "sub_category": "Graphs",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Uber", "Microsoft"],
        "concept_background": (
            "Prerequisites form a directed graph. Finishing all courses is possible if and only if the graph is a DAG (has no cycle)—checked via Kahn's BFS using indegrees."
        ),
        "description": (
            "There are `num_courses` labeled 0 to num_courses-1. Given `prerequisites` pairs `[a, b]` meaning you must take `b` before `a`, "
            "return True if you can finish all courses."
        ),
        "examples": [
            {"input": "num_courses = 2, prerequisites = [[1,0]]", "output": "True"},
            {"input": "num_courses = 2, prerequisites = [[1,0],[0,1]]", "output": "False"},
        ],
        "constraints": ["1 <= num_courses <= 2000"],
        "starter_code": "from collections import deque\n\ndef can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:\n    pass\n",
        "test_cases": [
            {"input": {"num_courses": 2, "prerequisites": [[1, 0]]}, "expected": True},
            {"input": {"num_courses": 2, "prerequisites": [[1, 0], [0, 1]]}, "expected": False},
        ],
        "hints": [
            "Model courses as nodes and prerequisites b -> a as directed edges. What prevents completion?",
            "Use Kahn's Topological Sort (BFS) by tracking each node's indegree.",
            "Enqueue all courses with indegree 0. Pop nodes, decrement neighbors' indegrees, push newly-0 nodes. Return visited == num_courses."
        ],
        "solution_code": (
            "from collections import deque\n\n"
            "def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:\n"
            "    adj = [[] for _ in range(num_courses)]\n"
            "    indeg = [0] * num_courses\n"
            "    for course, pre in prerequisites:\n"
            "        adj[pre].append(course)\n"
            "        indeg[course] += 1\n"
            "    q = deque(i for i in range(num_courses) if indeg[i] == 0)\n"
            "    taken = 0\n"
            "    while q:\n"
            "        curr = q.popleft()\n"
            "        taken += 1\n"
            "        for nxt in adj[curr]:\n"
            "            indeg[nxt] -= 1\n"
            "            if indeg[nxt] == 0:\n"
            "                q.append(nxt)\n"
            "    return taken == num_courses\n"
        ),
        "solution_explanation": (
            "1. Build adjacency list `pre -> course` and compute `indeg` array.\n"
            "2. Push all 0-prerequisite courses into the BFS queue.\n"
            "3. Count courses completed; if fewer than `num_courses`, a cycle blocked the rest."
        ),
        "time_complexity": "O(V + E)",
        "space_complexity": "O(V + E)",
        "pattern": "Topological Sort (Kahn's BFS)",
        "tags": ["graphs", "topological-sort", "bfs"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_020",
        "title": "Climbing Stairs",
        "category": "DSA",
        "sub_category": "Dynamic Programming",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Amazon", "Adobe", "TCS", "Infosys"],
        "concept_background": (
            "To stand on step n, your previous step was either n-1 or n-2. Thus ways(n) = ways(n-1) + ways(n-2), the Fibonacci recurrence."
        ),
        "description": "You are climbing a staircase of `n` steps. Each time you can climb 1 or 2 steps. Return how many distinct ways you can climb to the top.",
        "examples": [
            {"input": "n = 3", "output": "3", "explanation": "1+1+1, 1+2, 2+1"},
        ],
        "constraints": ["1 <= n <= 45"],
        "starter_code": "def climb_stairs(n: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"n": 2}, "expected": 2},
            {"input": {"n": 3}, "expected": 3},
            {"input": {"n": 5}, "expected": 8},
        ],
        "hints": [
            "What are the only two steps you could have jumped from to reach step n?",
            "This reduces to 1D DP / Fibonacci: dp[i] = dp[i-1] + dp[i-2].",
            "Keep just two variables a, b = 1, 1 and update n-1 times in O(1) space."
        ],
        "solution_code": (
            "def climb_stairs(n: int) -> int:\n"
            "    if n <= 2:\n"
            "        return n\n"
            "    prev2, prev1 = 1, 2\n"
            "    for _ in range(3, n + 1):\n"
            "        prev2, prev1 = prev1, prev2 + prev1\n"
            "    return prev1\n"
        ),
        "solution_explanation": (
            "1. Base cases: 1 way for 1 step, 2 ways for 2 steps.\n"
            "2. Slide two variables `prev2` and `prev1` up to `n`.\n"
            "3. Avoids O(n) array memory."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "1D Dynamic Programming",
        "tags": ["dynamic-programming", "math"],
        "xp_reward": 50,
    },
    {
        "id": "dsa_021",
        "title": "Coin Change (Minimum Coins)",
        "category": "DSA",
        "sub_category": "Dynamic Programming",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Flipkart", "Microsoft"],
        "concept_background": (
            "Greedy picking largest coins fails on cases like coins=[1,3,4], amount=6 (greedy gives 4+1+1=3 coins, DP gives 3+3=2 coins). "
            "Unbounded Knapsack DP explores every sub-amount bottom-up."
        ),
        "description": "Given coin denominations `coins` and integer `amount`, return the fewest coins needed to make `amount`, or -1 if impossible.",
        "examples": [
            {"input": "coins = [1,2,5], amount = 11", "output": "3", "explanation": "11 = 5 + 5 + 1"},
            {"input": "coins = [2], amount = 3", "output": "-1"},
        ],
        "constraints": ["0 <= amount <= 10^4"],
        "starter_code": "def coin_change(coins: list[int], amount: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"coins": [1, 2, 5], "amount": 11}, "expected": 3},
            {"input": {"coins": [2], "amount": 3}, "expected": -1},
            {"input": {"coins": [1, 3, 4], "amount": 6}, "expected": 2},
        ],
        "hints": [
            "Why does always picking the biggest coin fail for coins=[1,3,4], amount=6?",
            "Use bottom-up 1D DP where dp[a] is the minimum coins needed for amount a.",
            "Initialize dp = [amount + 1] * (amount + 1) with dp[0] = 0. For each a from 1..amount and coin c <= a: dp[a] = min(dp[a], 1 + dp[a - c])."
        ],
        "solution_code": (
            "def coin_change(coins: list[int], amount: int) -> int:\n"
            "    dp = [amount + 1] * (amount + 1)\n"
            "    dp[0] = 0\n"
            "    for a in range(1, amount + 1):\n"
            "        for c in coins:\n"
            "            if c <= a:\n"
            "                dp[a] = min(dp[a], 1 + dp[a - c])\n"
            "    return dp[amount] if dp[amount] <= amount else -1\n"
        ),
        "solution_explanation": (
            "1. Use `amount + 1` as infinity sentinel since max coins is `amount`.\n"
            "2. Build `dp[1..amount]` by trying every valid coin `c <= a`.\n"
            "3. Return `-1` if `dp[amount]` stayed at infinity."
        ),
        "time_complexity": "O(amount * len(coins))",
        "space_complexity": "O(amount)",
        "pattern": "Unbounded Knapsack DP",
        "tags": ["dynamic-programming", "knapsack"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_022",
        "title": "Longest Common Subsequence",
        "category": "DSA",
        "sub_category": "Dynamic Programming",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Microsoft", "Atlassian"],
        "concept_background": (
            "2D String DP compares prefixes `text1[:i]` and `text2[:j]`: matching characters extend the diagonal `1 + dp[i-1][j-1]`, "
            "while mismatches take `max(dp[i-1][j], dp[i][j-1])`."
        ),
        "description": "Given two strings `text1` and `text2`, return the length of their longest common subsequence.",
        "examples": [
            {"input": 'text1 = "abcde", text2 = "ace"', "output": "3", "explanation": "LCS is 'ace'"},
        ],
        "constraints": ["1 <= text1.length, text2.length <= 1000"],
        "starter_code": "def longest_common_subsequence(text1: str, text2: str) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"text1": "abcde", "text2": "ace"}, "expected": 3},
            {"input": {"text1": "abc", "text2": "def"}, "expected": 0},
        ],
        "hints": [
            "Compare the last characters of two prefixes: what if they match vs differ?",
            "Define dp[i][j] as the LCS length of text1[:i] and text2[:j].",
            "If text1[i-1] == text2[j-1]: dp[i][j] = 1 + dp[i-1][j-1], else max(dp[i-1][j], dp[i][j-1])."
        ],
        "solution_code": (
            "def longest_common_subsequence(text1: str, text2: str) -> int:\n"
            "    m, n = len(text1), len(text2)\n"
            "    dp = [[0] * (n + 1) for _ in range(m + 1)]\n"
            "    for i in range(1, m + 1):\n"
            "        for j in range(1, n + 1):\n"
            "            if text1[i - 1] == text2[j - 1]:\n"
            "                dp[i][j] = 1 + dp[i - 1][j - 1]\n"
            "            else:\n"
            "                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])\n"
            "    return dp[m][n]\n"
        ),
        "solution_explanation": (
            "1. Create an `(m+1) x (n+1)` DP table padded with zeros.\n"
            "2. Matching characters add 1 to the previous prefix pair.\n"
            "3. Mismatches skip one character from either string and take the best."
        ),
        "time_complexity": "O(m * n)",
        "space_complexity": "O(m * n)",
        "pattern": "2D String DP",
        "tags": ["dynamic-programming", "strings"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_023",
        "title": "0/1 Knapsack Problem",
        "category": "DSA",
        "sub_category": "Dynamic Programming",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Flipkart", "Goldman Sachs"],
        "concept_background": (
            "Each item can be included at most once (0 or 1). Iterating capacity backwards in a 1D DP array prevents using the same item multiple times."
        ),
        "description": (
            "Given item weights `weights`, item values `values`, and knapsack capacity `capacity`, "
            "return the maximum total value you can carry without exceeding `capacity`."
        ),
        "examples": [
            {"input": "weights = [1,3,4,5], values = [1,4,5,7], capacity = 7", "output": "9", "explanation": "Items with weight 3+4 give value 4+5=9."},
        ],
        "constraints": ["1 <= n <= 500"],
        "starter_code": "def knapsack(weights: list[int], values: list[int], capacity: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"weights": [1, 3, 4, 5], "values": [1, 4, 5, 7], "capacity": 7}, "expected": 9},
            {"input": {"weights": [2, 3, 4], "values": [3, 4, 5], "capacity": 5}, "expected": 7},
        ],
        "hints": [
            "For each item i, you either skip it or take it (if weight[i] <= remaining capacity).",
            "Use 1D DP dp[w] representing best value for capacity w.",
            "Loop w backwards from capacity down to weights[i]: dp[w] = max(dp[w], values[i] + dp[w - weights[i]])."
        ],
        "solution_code": (
            "def knapsack(weights: list[int], values: list[int], capacity: int) -> int:\n"
            "    dp = [0] * (capacity + 1)\n"
            "    for wt, val in zip(weights, values):\n"
            "        for w in range(capacity, wt - 1, -1):\n"
            "            dp[w] = max(dp[w], val + dp[w - wt])\n"
            "    return dp[capacity]\n"
        ),
        "solution_explanation": (
            "1. `dp[w]` tracks the maximum value achievable with capacity `w`.\n"
            "2. Reverse iteration ensures `dp[w - wt]` comes from previous items only.\n"
            "3. Final answer lies in `dp[capacity]`."
        ),
        "time_complexity": "O(n * capacity)",
        "space_complexity": "O(capacity)",
        "pattern": "0/1 Knapsack DP",
        "tags": ["dynamic-programming", "knapsack"],
        "xp_reward": 100,
    },
    {
        "id": "dsa_024",
        "title": "Merge K Sorted Lists (Min-Heap)",
        "category": "DSA",
        "sub_category": "Heaps",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "concept_background": (
            "A Min-Heap of size k always gives the global smallest head across k sorted lists in O(log k) time, reducing total merge time from O(Nk) to O(N log k)."
        ),
        "description": "Given `lists`, a list of k sorted Python lists (or arrays), merge them into a single sorted list using a Min-Heap.",
        "examples": [
            {"input": "lists = [[1,4,5],[1,3,4],[2,6]]", "output": "[1,1,2,3,4,4,5,6]"},
        ],
        "constraints": ["0 <= k <= 10^4"],
        "starter_code": "import heapq\n\ndef merge_k_lists(lists: list[list[int]]) -> list[int]:\n    pass\n",
        "test_cases": [
            {"input": {"lists": [[1, 4, 5], [1, 3, 4], [2, 6]]}, "expected": [1, 1, 2, 3, 4, 4, 5, 6]},
            {"input": {"lists": []}, "expected": []},
        ],
        "hints": [
            "Comparing the front of all k lists linearly takes O(k) per element.",
            "Push (value, list_index, elem_index) tuples into Python's heapq min-heap.",
            "Pop the smallest tuple, append value to result, and push the next element from that same list if one exists."
        ],
        "solution_code": (
            "import heapq\n\n"
            "def merge_k_lists(lists: list[list[int]]) -> list[int]:\n"
            "    heap = []\n"
            "    for idx, arr in enumerate(lists):\n"
            "        if arr:\n"
            "            heapq.heappush(heap, (arr[0], idx, 0))\n"
            "    res = []\n"
            "    while heap:\n"
            "        val, list_idx, elem_idx = heapq.heappop(heap)\n"
            "        res.append(val)\n"
            "        if elem_idx + 1 < len(lists[list_idx]):\n"
            "            nxt = lists[list_idx][elem_idx + 1]\n"
            "            heapq.heappush(heap, (nxt, list_idx, elem_idx + 1))\n"
            "    return res\n"
        ),
        "solution_explanation": (
            "1. Seed min-heap with the first item of every non-empty list.\n"
            "2. Pop the global minimum and push the successor from that same list.\n"
            "3. Heap size never exceeds `k` -> O(N log k) total."
        ),
        "time_complexity": "O(N log k)",
        "space_complexity": "O(k)",
        "pattern": "K-Way Merge / Min-Heap",
        "tags": ["heap", "divide-and-conquer"],
        "xp_reward": 200,
    },
    {
        "id": "dsa_025",
        "title": "Sliding Window Maximum",
        "category": "DSA",
        "sub_category": "Queue / Deque",
        "difficulty": "Hard",
        "question_type": "coding",
        "companies": ["Google", "Amazon", "Microsoft"],
        "concept_background": (
            "A Monotonic Decreasing Deque stores indices of candidate maximums in decreasing value order. "
            "Expired indices fall off the front and smaller dominated elements are popped from the back in amortized O(1)."
        ),
        "description": "Given an integer array `nums` and sliding window size `k`, return the maximum value inside each window of size `k`.",
        "examples": [
            {"input": "nums = [1,3,-1,-3,5,3,6,7], k = 3", "output": "[3,3,5,5,6,7]"},
        ],
        "constraints": ["1 <= k <= nums.length <= 10^5"],
        "starter_code": "from collections import deque\n\ndef max_sliding_window(nums: list[int], k: int) -> list[int]:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [1, 3, -1, -3, 5, 3, 6, 7], "k": 3}, "expected": [3, 3, 5, 5, 6, 7]},
            {"input": {"nums": [1], "k": 1}, "expected": [1]},
        ],
        "hints": [
            "If an element entering the window is larger than elements before it, those older smaller elements can NEVER be the max again.",
            "Maintain a monotonic decreasing deque of indices.",
            "Pop left if dq[0] <= i - k; pop right while nums[dq[-1]] <= nums[i]; append i; once i >= k - 1 record nums[dq[0]]."
        ],
        "solution_code": (
            "from collections import deque\n\n"
            "def max_sliding_window(nums: list[int], k: int) -> list[int]:\n"
            "    dq = deque()\n"
            "    res = []\n"
            "    for i, val in enumerate(nums):\n"
            "        if dq and dq[0] <= i - k:\n"
            "            dq.popleft()\n"
            "        while dq and nums[dq[-1]] <= val:\n"
            "            dq.pop()\n"
            "        dq.append(i)\n"
            "        if i >= k - 1:\n"
            "            res.append(nums[dq[0]])\n"
            "    return res\n"
        ),
        "solution_explanation": (
            "1. Drop expired index from left if outside `[i-k+1, i]`.\n"
            "2. Pop smaller elements from right so `dq` remains decreasing.\n"
            "3. Front of `dq` is always the current window's maximum."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(k)",
        "pattern": "Monotonic Deque",
        "tags": ["sliding-window", "deque", "queue"],
        "xp_reward": 200,
    },

    # =========================================================================
    # LOGIC & CRITICAL THINKING (7 questions)
    # =========================================================================
    {
        "id": "logic_001",
        "title": "Find the Missing Number (XOR / Math)",
        "category": "Logic",
        "sub_category": "Bit Manipulation",
        "difficulty": "Easy",
        "question_type": "coding",
        "companies": ["Amazon", "TCS", "Wipro", "Infosys"],
        "concept_background": (
            "XOR cancels identical pairs (x ^ x = 0 and x ^ 0 = x). XORing all indices 0..n with all array elements cancels every present number, leaving only the missing one."
        ),
        "description": "Given an array `nums` containing `n` distinct numbers in the range `[0, n]`, return the single missing number in O(n) time and O(1) space.",
        "examples": [
            {"input": "nums = [3, 0, 1]", "output": "2"},
            {"input": "nums = [9,6,4,2,3,5,7,0,1]", "output": "8"},
        ],
        "constraints": ["n == nums.length", "O(1) extra space"],
        "starter_code": "def missing_number(nums: list[int]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [3, 0, 1]}, "expected": 2},
            {"input": {"nums": [0, 1]}, "expected": 2},
            {"input": {"nums": [9, 6, 4, 2, 3, 5, 7, 0, 1]}, "expected": 8},
        ],
        "hints": [
            "Both Gauss's sum formula n*(n+1)//2 and XOR solve this without extra space.",
            "XOR every index i with nums[i], starting from n.",
            "ans = len(nums); for i, v in enumerate(nums): ans ^= i ^ v; return ans."
        ],
        "solution_code": (
            "def missing_number(nums: list[int]) -> int:\n"
            "    ans = len(nums)\n"
            "    for i, val in enumerate(nums):\n"
            "        ans ^= i ^ val\n"
            "    return ans\n"
        ),
        "solution_explanation": (
            "1. Start `ans = n` to include the upper bound `n`.\n"
            "2. XOR with every `i` (0..n-1) and every `val` in `nums`.\n"
            "3. All present numbers cancel out, leaving only the missing number without overflow."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "XOR Cancellation",
        "tags": ["bit-manipulation", "math", "logic"],
        "xp_reward": 50,
    },
    {
        "id": "logic_002",
        "title": "Majority Element (Boyer-Moore Voting)",
        "category": "Logic",
        "sub_category": "Critical Thinking",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Amazon", "Google", "Microsoft", "Goldman Sachs"],
        "concept_background": (
            "If one candidate appears more than n/2 times, pairing off and cancelling every different pair guarantees the majority candidate survives at the end."
        ),
        "description": "Given an array `nums` of size `n`, return the majority element (appears strictly more than n/2 times) in O(n) time and O(1) space.",
        "examples": [
            {"input": "nums = [2,2,1,1,1,2,2]", "output": "2"},
        ],
        "constraints": ["Majority element always exists", "O(1) extra space"],
        "starter_code": "def majority_element(nums: list[int]) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"nums": [3, 2, 3]}, "expected": 3},
            {"input": {"nums": [2, 2, 1, 1, 1, 2, 2]}, "expected": 2},
        ],
        "hints": [
            "A hash map uses O(n) space. Think of an election where opposing votes cancel each other.",
            "Use Boyer-Moore Voting Algorithm with candidate and count.",
            "If count == 0, set candidate = num. Increment count if num == candidate else decrement."
        ],
        "solution_code": (
            "def majority_element(nums: list[int]) -> int:\n"
            "    candidate, count = None, 0\n"
            "    for num in nums:\n"
            "        if count == 0:\n"
            "            candidate = num\n"
            "        count += 1 if num == candidate else -1\n"
            "    return candidate\n"
        ),
        "solution_explanation": (
            "1. Track a `candidate` and net lead `count`.\n"
            "2. Equal elements reinforce `count`; different elements cancel it out.\n"
            "3. Because the majority exceeds n/2, its net votes remain positive."
        ),
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "pattern": "Boyer-Moore Voting",
        "tags": ["logic", "arrays", "voting"],
        "xp_reward": 100,
    },
    {
        "id": "logic_003",
        "title": "Add Two Numbers Without + or - Operator",
        "category": "Logic",
        "sub_category": "Bit Manipulation",
        "difficulty": "Medium",
        "question_type": "coding",
        "companies": ["Microsoft", "Qualcomm", "Amazon"],
        "concept_background": (
            "Half-adder logic in digital hardware: XOR (`a ^ b`) computes sum bits without carry, while `(a & b) << 1` computes carry bits until carry becomes 0."
        ),
        "description": "Given two non-negative integers `a` and `b`, return their sum without using `+` or `-` operators.",
        "examples": [
            {"input": "a = 5, b = 7", "output": "12"},
        ],
        "constraints": ["0 <= a, b <= 10^9"],
        "starter_code": "def add_without_plus(a: int, b: int) -> int:\n    pass\n",
        "test_cases": [
            {"input": {"a": 5, "b": 7}, "expected": 12},
            {"input": {"a": 0, "b": 15}, "expected": 15},
        ],
        "hints": [
            "How does binary addition work bit-by-bit (sum bit and carry bit)?",
            "Use XOR for sum without carry and AND shifted left by 1 for carry.",
            "While b != 0: a, b = a ^ b, (a & b) << 1; return a."
        ],
        "solution_code": (
            "def add_without_plus(a: int, b: int) -> int:\n"
            "    while b != 0:\n"
            "        carry = (a & b) << 1\n"
            "        a = a ^ b\n"
            "        b = carry\n"
            "    return a\n"
        ),
        "solution_explanation": (
            "1. `a ^ b` adds bits ignoring carries.\n"
            "2. `(a & b) << 1` finds positions where both bits were 1 and shifts the carry left.\n"
            "3. Repeat until `carry == 0`."
        ),
        "time_complexity": "O(log(max(a, b)))",
        "space_complexity": "O(1)",
        "pattern": "Bitwise Half-Adder",
        "tags": ["bit-manipulation", "logic"],
        "xp_reward": 100,
    },
    {
        "id": "logic_004",
        "title": "Two Eggs and 100 Floors Puzzle",
        "category": "Logic",
        "sub_category": "Critical Thinking Puzzles",
        "difficulty": "Hard",
        "question_type": "theory",
        "companies": ["Google", "Microsoft", "Goldman Sachs", "DE Shaw"],
        "concept_background": (
            "Minimax optimization balances worst-case drops across every step: if the first egg goes up by decreasing step sizes (x, x-1, x-2...), "
            "any break keeps total drops constant at x."
        ),
        "description": (
            "You have 2 identical eggs and a 100-floor building. Find the minimum number of drops required in the worst case "
            "to determine the highest floor from which an egg can drop without breaking. Explain your reasoning."
        ),
        "expected_keywords": ["14", "minimax", "decreasing step", "14, 27, 39", "x(x+1)/2", "worst case", "linear search"],
        "hints": [
            "If you jump by fixed intervals of 10, breaking at floor 100 takes 10 + 9 = 19 drops. Can you balance early vs late drops?",
            "Make each jump 1 smaller than the previous so total drops (big jumps + linear scan with 2nd egg) stays equal.",
            "Solve x + (x-1) + ... + 1 >= 100 => x(x+1)/2 >= 100 => x = 14 (floors 14, 27, 39, 50, ...)."
        ],
        "solution_code": "",
        "solution_explanation": (
            "Answer: **14 drops** in the worst case.\n"
            "1. Let the worst-case maximum drops be `x`. Start dropping the 1st egg at floor `x`.\n"
            "2. If it breaks, test floors `1..x-1` linearly with the 2nd egg (total = `x` drops).\n"
            "3. If it survives, jump `x - 1` floors next (to `x + x - 1`), so a break still takes at most `x` total drops.\n"
            "4. Total floors covered: `x(x+1)/2 >= 100` -> `x = 14` (14*15/2 = 105)."
        ),
        "time_complexity": "O(sqrt(N))",
        "space_complexity": "O(1)",
        "pattern": "Minimax Balancing",
        "tags": ["puzzles", "logic", "critical-thinking"],
        "xp_reward": 200,
    },
    {
        "id": "logic_005",
        "title": "25 Horses & 5 Tracks — Find Top 3 Fastest",
        "category": "Logic",
        "sub_category": "Critical Thinking Puzzles",
        "difficulty": "Hard",
        "question_type": "theory",
        "companies": ["Google", "Amazon", "Adobe", "Goldman Sachs"],
        "concept_background": (
            "Without a stopwatch, races only yield relative ordering. Eliminating impossible contenders via transitivity minimizes total races."
        ),
        "description": (
            "You have 25 horses and a race track with 5 lanes (no stopwatch). "
            "What is the minimum number of races needed to guarantee finding the fastest 3 horses? Explain every race step-by-step."
        ),
        "expected_keywords": ["7 races", "5 races", "winners", "6th race", "7th race", "top 3", "eliminate"],
        "hints": [
            "First race all 25 horses in 5 groups of 5. What does racing the 5 group winners in Race 6 tell you?",
            "After Race 6, you know the #1 fastest horse overall—and can eliminate entire slower groups and positions.",
            "Only 5 candidates remain for 2nd and 3rd place: 2nd & 3rd from Group A, 1st & 2nd from Group B, and 1st from Group C. Race those 5 in Race 7!"
        ],
        "solution_code": "",
        "solution_explanation": (
            "Answer: **7 races**.\n"
            "1. **Races 1–5:** Split into 5 groups (A, B, C, D, E) of 5 horses each.\n"
            "2. **Race 6:** Race the 5 group winners (A1, B1, C1, D1, E1). Suppose A1 > B1 > C1 > D1 > E1. So **A1 is #1 overall**, and D/E groups are completely eliminated.\n"
            "3. **Eliminate impossibles:** C2, C3, B3, A4, A5 cannot be in top 3.\n"
            "4. **Race 7:** Race the remaining 5 contenders: **A2, A3, B1, B2, C1**. Top 2 from Race 7 are #2 and #3 overall!"
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Transitive Elimination",
        "tags": ["puzzles", "logic", "critical-thinking"],
        "xp_reward": 200,
    },
    {
        "id": "logic_006",
        "title": "Burning Ropes — Measure 45 Minutes",
        "category": "Logic",
        "sub_category": "Critical Thinking Puzzles",
        "difficulty": "Medium",
        "question_type": "theory",
        "companies": ["TCS", "Infosys", "Microsoft", "Zoho"],
        "concept_background": (
            "Non-uniform ropes burn unevenly by length, so cutting them in half doesn't give 30 minutes. Lighting BOTH ends halves total burn time regardless of density!"
        ),
        "description": (
            "You have two ropes that each burn completely in exactly 60 minutes, but they burn at non-uniform rates. "
            "Using only a lighter, how do you measure exactly 45 minutes?"
        ),
        "expected_keywords": ["both ends", "30 minutes", "45", "rope 1", "rope 2", "light"],
        "hints": [
            "Cutting a rope in half won't work because density varies. How can you burn a 60-min rope in 30 mins?",
            "Light Rope 1 from both ends AND Rope 2 from one end at t = 0.",
            "When Rope 1 finishes at t=30, Rope 2 has 30 minutes left—light Rope 2's other end so it finishes in 15 more minutes!"
        ],
        "solution_code": "",
        "solution_explanation": (
            "1. At `t = 0`: light **both ends** of Rope A and **one end** of Rope B.\n"
            "2. At `t = 30 min`: Rope A burns out completely. Rope B now has exactly 30 min of burn time left.\n"
            "3. Immediately light the **other end** of Rope B.\n"
            "4. Rope B burns out in `30 / 2 = 15 min` -> total elapsed = **45 minutes**."
        ),
        "time_complexity": "N/A",
        "space_complexity": "N/A",
        "pattern": "Rate Doubling",
        "tags": ["puzzles", "logic", "critical-thinking"],
        "xp_reward": 100,
    },
    {
        "id": "logic_007",
        "title": "Sort a 100 GB File Using Only 1 GB RAM",
        "category": "Logic",
        "sub_category": "Systems & Logic",
        "difficulty": "Hard",
        "question_type": "theory",
        "companies": ["Google", "Amazon", "Flipkart", "Uber"],
        "concept_background": (
            "External Merge Sort handles datasets larger than RAM by sorting memory-sized chunks on disk and performing a K-way merge using bounded buffers."
        ),
        "description": (
            "You have a 100 GB file of numbers on disk and only 1 GB of RAM available. "
            "Explain step-by-step how you would sort the entire file efficiently."
        ),
        "expected_keywords": ["external merge sort", "chunks", "100", "k-way merge", "min-heap", "buffer", "disk"],
        "hints": [
            "You cannot load 100 GB at once, but you CAN sort 1 GB chunks in RAM.",
            "Break into ~100 sorted chunk files (Phase 1), then combine them (Phase 2).",
            "In Phase 2, allocate small input buffers per chunk + 1 output buffer in RAM, and run a 100-way merge using a Min-Heap."
        ],
        "solution_code": "",
        "solution_explanation": (
            "**External Merge Sort:**\n"
            "1. **Split & Sort (Map):** Read 1 GB at a time (or ~800 MB leaving headroom), sort in RAM (Timsort/Quicksort), and write ~100–125 sorted temp files to disk.\n"
            "2. **K-Way Merge:** Reserve ~8 MB input buffer for each sorted chunk and ~100 MB output buffer in RAM.\n"
            "3. Push the head element of each buffer into a **Min-Heap**, pop the smallest into the output buffer (flushing to final file when full), and refill empty chunk buffers from disk."
        ),
        "time_complexity": "O(N log N) with minimal disk passes",
        "space_complexity": "O(RAM)",
        "pattern": "External Merge Sort",
        "tags": ["sorting", "system-design", "heap", "logic"],
        "xp_reward": 200,
    },
]
