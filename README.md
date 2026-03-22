# Financial Growth Trends | Array

## Overview
This project solves a financial analytics interview problem where a sorted array of yearly growth percentages is given, and the goal is to return a sorted array of the squared values.

## Problem Statement
Given an array `growthPercentages` sorted in non-decreasing order, return an array of the squared growth percentages, also sorted in non-decreasing order.

### Example 1
Input:
```python
[-5, -2, 0, 3, 10]
```

Output:
```python
[0, 4, 9, 25, 100]
```

### Example 2
Input:
```python
[-8, -3, 2, 4, 12]
```

Output:
```python
[4, 9, 16, 64, 144]
```

## Solution Approach
I used an optimized two-pointer approach:
- One pointer starts at the beginning
- One pointer starts at the end
- Compare the squares of both values
- Place the larger square into the result array from right to left

This works because the input array is already sorted.

## Files
- `financial_growth_trends.py` - main solution
- `test_financial_growth_trends.py` - unit tests
- `README.md` - documentation
- `diagrams/flowchart.md` - flowchart for interview explanation

## Clarifying Questions
1. Is the input array always sorted in non-decreasing order?
2. Can the array include negative, zero, and positive values?
3. Should I return a new array or modify the input?
4. Are duplicates allowed?
5. How should an empty array be handled?
6. Should I optimize beyond a basic square-and-sort solution?

## How to Run
```bash
python financial_growth_trends.py
```

## How to Run Tests
```bash
python -m unittest test_financial_growth_trends.py
```

## Test Cases

### Normal Cases
1. Mixed negative and positive values
2. Another mixed example from the prompt
3. All positive values

### Edge Cases
1. Empty array
2. Single element
3. All negative values

## Time Complexity
- Brute-force approach: `O(n log n)`
- Optimized two-pointer approach: `O(n)`

## Space Complexity
- `O(n)` for the result array

## Optimization Discussion
A basic approach would square every value and then sort the result. That works, but sorting increases the time complexity to `O(n log n)`.

This solution improves that by using the fact that the input array is already sorted. Since the largest absolute value must be at one of the ends, we can compare both ends and place the larger square into the result array from back to front in one pass.

This improves the runtime to `O(n)`.