# Part 9 – Problem Solving / DSA for SDET Interviews (Weeks 11–12)

SDET interviews use **easy** and some **medium** problems. The goal is to solve them alone in 20–30 minutes while explaining your thinking.

## 9.1 The 6-step method (say it out loud)

1. **Restate** the problem and ask about edge cases (empty? duplicates? negatives? case-sensitive?).
2. **Example:** work a small example by hand.
3. **Brute force:** describe the simple solution and its cost.
4. **Improve:** usually with a Map/Set, two pointers, or sorting.
5. **Code** cleanly with good names.
6. **Test** it yourself: normal, empty, single element, edge cases. As a tester, this is where you shine.

## 9.2 Big-O in plain words

| Big-O | Meaning | Example |
|---|---|---|
| O(1) | Constant – same time any size | `map.get(key)`, `arr[0]` |
| O(log n) | Halves each step | Binary search |
| O(n) | One pass | Loop over an array |
| O(n log n) | Sorting | `arr.sort()` |
| O(n²) | Loop inside loop | Compare every pair |

Space complexity = extra memory used (a new Map of size n is O(n) space).

## 9.3 Data structures you need

| Structure | TypeScript | Good for |
|---|---|---|
| Array | `number[]` | Ordered data, index access O(1) |
| String | `string` | Text; immutable – build with arrays then `join` |
| Map | `new Map<K, V>()` | Counting, lookup in O(1) |
| Set | `new Set<T>()` | Uniqueness, "seen before?" in O(1) |
| Stack | array with `push`/`pop` | Last-in-first-out: brackets, undo |
| Queue | array with `push`/`shift` | First-in-first-out: BFS, tasks |
| Object as map | `Record<string, number>` | Simple counting |

## 9.4 Pattern 1 – Hash map / set

**Two Sum** – return indices of two numbers adding to target.

```typescript
function twoSum(nums: number[], target: number): number[] {
  const seen = new Map<number, number>();          // value -> index
  for (let i = 0; i < nums.length; i++) {
    const need = target - nums[i];
    if (seen.has(need)) return [seen.get(need)!, i];
    seen.set(nums[i], i);
  }
  return [];
}   // O(n) time, O(n) space
```

**Contains duplicate**

```typescript
const hasDuplicate = (nums: number[]) => new Set(nums).size !== nums.length;
```

**Valid anagram**

```typescript
function isAnagram(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  const count = new Map<string, number>();
  for (const c of a) count.set(c, (count.get(c) ?? 0) + 1);
  for (const c of b) {
    if (!count.get(c)) return false;
    count.set(c, count.get(c)! - 1);
  }
  return true;
}
```

**First non-repeating character**

```typescript
function firstUnique(s: string): string | null {
  const count = new Map<string, number>();
  for (const c of s) count.set(c, (count.get(c) ?? 0) + 1);
  for (const c of s) if (count.get(c) === 1) return c;
  return null;
}
```

## 9.5 Pattern 2 – Two pointers

**Valid palindrome** (ignore non-letters and case)

```typescript
function isPalindrome(s: string): boolean {
  const clean = s.toLowerCase().replace(/[^a-z0-9]/g, '');
  let left = 0, right = clean.length - 1;
  while (left < right) {
    if (clean[left] !== clean[right]) return false;
    left++; right--;
  }
  return true;
}
```

**Move zeroes to the end** (keep order)

```typescript
function moveZeroes(nums: number[]): number[] {
  let write = 0;
  for (const n of nums) if (n !== 0) nums[write++] = n;
  while (write < nums.length) nums[write++] = 0;
  return nums;
}
```

**Merge two sorted arrays**

```typescript
function mergeSorted(a: number[], b: number[]): number[] {
  const out: number[] = [];
  let i = 0, j = 0;
  while (i < a.length && j < b.length) out.push(a[i] <= b[j] ? a[i++] : b[j++]);
  return out.concat(a.slice(i), b.slice(j));
}
```

## 9.6 Pattern 3 – Sliding window

**Best time to buy and sell stock** (max profit, one buy then one sell)

```typescript
function maxProfit(prices: number[]): number {
  let minPrice = Infinity, best = 0;
  for (const p of prices) {
    minPrice = Math.min(minPrice, p);
    best = Math.max(best, p - minPrice);
  }
  return best;
}
```

**Longest substring without repeating characters** (medium)

```typescript
function longestUnique(s: string): number {
  const lastSeen = new Map<string, number>();
  let start = 0, best = 0;
  for (let end = 0; end < s.length; end++) {
    const c = s[end];
    if (lastSeen.has(c) && lastSeen.get(c)! >= start) start = lastSeen.get(c)! + 1;
    lastSeen.set(c, end);
    best = Math.max(best, end - start + 1);
  }
  return best;
}
```

## 9.7 Pattern 4 – Strings

```typescript
const reverseWords = (s: string) => s.trim().split(/\s+/).reverse().join(' ');

function longestCommonPrefix(words: string[]): string {
  if (words.length === 0) return '';
  let prefix = words[0];
  for (const w of words) while (!w.startsWith(prefix)) prefix = prefix.slice(0, -1);
  return prefix;
}

function compress(s: string): string {          // "aaabcc" -> "a3b1c2"
  let out = '';
  for (let i = 0; i < s.length; ) {
    let j = i;
    while (j < s.length && s[j] === s[i]) j++;
    out += s[i] + (j - i);
    i = j;
  }
  return out;
}
```

## 9.8 Pattern 5 – Counting / frequency

```typescript
function topKFrequent(words: string[], k: number): string[] {
  const count = new Map<string, number>();
  for (const w of words) count.set(w, (count.get(w) ?? 0) + 1);
  return [...count.entries()].sort((a, b) => b[1] - a[1]).slice(0, k).map(([w]) => w);
}

function majority(nums: number[]): number {     // element appearing > n/2 times
  const count = new Map<number, number>();
  for (const n of nums) {
    count.set(n, (count.get(n) ?? 0) + 1);
    if (count.get(n)! > nums.length / 2) return n;
  }
  return -1;
}
```

## 9.9 Pattern 6 – Stack

**Valid parentheses**

```typescript
function isValid(s: string): boolean {
  const pairs: Record<string, string> = { ')': '(', ']': '[', '}': '{' };
  const stack: string[] = [];
  for (const c of s) {
    if ('([{'.includes(c)) stack.push(c);
    else if (stack.pop() !== pairs[c]) return false;
  }
  return stack.length === 0;
}
```

## 9.10 Pattern 7 – Sorting and scanning

```typescript
function missingNumber(nums: number[]): number {    // numbers 0..n, one missing
  const n = nums.length;
  const expected = (n * (n + 1)) / 2;
  return expected - nums.reduce((a, b) => a + b, 0);
}

function mergeIntervals(intervals: number[][]): number[][] {   // medium
  intervals.sort((a, b) => a[0] - b[0]);
  const out: number[][] = [];
  for (const [s, e] of intervals) {
    const last = out[out.length - 1];
    if (last && s <= last[1]) last[1] = Math.max(last[1], e);
    else out.push([s, e]);
  }
  return out;
}

function binarySearch(sorted: number[], target: number): number {
  let lo = 0, hi = sorted.length - 1;
  while (lo <= hi) {
    const mid = Math.floor((lo + hi) / 2);
    if (sorted[mid] === target) return mid;
    if (sorted[mid] < target) lo = mid + 1; else hi = mid - 1;
  }
  return -1;
}
```

## 9.11 Pattern 8 – Simple recursion

```typescript
const factorial = (n: number): number => (n <= 1 ? 1 : n * factorial(n - 1));

function fib(n: number, memo = new Map<number, number>()): number {
  if (n <= 1) return n;
  if (memo.has(n)) return memo.get(n)!;
  const v = fib(n - 1, memo) + fib(n - 2, memo);
  memo.set(n, v);
  return v;
}

function flatten(arr: unknown[]): unknown[] {
  return arr.reduce<unknown[]>((out, x) => out.concat(Array.isArray(x) ? flatten(x) : [x]), []);
}
```

## 9.12 Problem list – 60 problems (tick as you go)

**Hash map / set (10):**
- [ ] Two Sum
- [ ] Contains Duplicate
- [ ] Valid Anagram
- [ ] First Unique Character in a String
- [ ] Ransom Note
- [ ] Intersection of Two Arrays
- [ ] Happy Number
- [ ] Isomorphic Strings
- [ ] Word Pattern
- [ ] Group Anagrams (medium)

**Two pointers (8):**
- [ ] Valid Palindrome
- [ ] Reverse String
- [ ] Merge Sorted Array
- [ ] Move Zeroes
- [ ] Remove Duplicates from Sorted Array
- [ ] Squares of a Sorted Array
- [ ] Is Subsequence
- [ ] Container With Most Water (medium)

**Sliding window (5):**
- [ ] Best Time to Buy and Sell Stock
- [ ] Maximum Average Subarray I
- [ ] Contains Duplicate II
- [ ] Longest Substring Without Repeating Characters (medium)
- [ ] Minimum Size Subarray Sum (medium)

**Strings (8):**
- [ ] Reverse Words in a String
- [ ] Length of Last Word
- [ ] Longest Common Prefix
- [ ] Valid Palindrome II
- [ ] String Compression
- [ ] Count and Say
- [ ] Roman to Integer
- [ ] Find the Index of the First Occurrence in a String

**Counting (5):**
- [ ] Majority Element
- [ ] Single Number
- [ ] Top K Frequent Elements (medium)
- [ ] Sort Characters by Frequency (medium)
- [ ] Find All Numbers Disappeared in an Array

**Stack / queue (5):**
- [ ] Valid Parentheses
- [ ] Backspace String Compare
- [ ] Min Stack (medium)
- [ ] Implement Queue using Stacks
- [ ] Daily Temperatures (medium)

**Sorting / searching (7):**
- [ ] Missing Number
- [ ] Binary Search
- [ ] Search Insert Position
- [ ] First Bad Version
- [ ] Merge Intervals (medium)
- [ ] Kth Largest Element in an Array (medium)
- [ ] Sort Colors (medium)

**Recursion / linked list (5):**
- [ ] Fibonacci Number
- [ ] Power of Two
- [ ] Reverse Linked List
- [ ] Merge Two Sorted Lists
- [ ] Linked List Cycle

**Tester-style coding tasks (7):**
- [ ] Validate every row of a JSON array (types, required fields)
- [ ] Compare two API responses and list differences
- [ ] Check an array is sorted ascending / descending
- [ ] Find broken links in a list of URLs (async)
- [ ] Count log lines by status code and print the top 5
- [ ] Retry an async function up to N times with a delay
- [ ] Parse a query string into an object

## 9.13 Phase 5 check

- [ ] Solve 3 random easy problems in 30 minutes each, explaining aloud, without AI
- [ ] For each: state time/space complexity and 3 test cases
