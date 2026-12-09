# Problem: Given a list of numbers `nums` and a `target` sum,
# find the indices of two elements that add up to `target`.
# Return `(i, j)` if found, or `None` if no pair adds up to `target`.


def find_two_sum(nums, target):
    """Return the indices of two numbers that add up to target, or None."""
    seen = {}
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return seen[need], i
        seen[num] = i
    return None


if __name__ == "__main__":
    result = find_two_sum([2, 7, 11, 15], 9)
    print(f"Indices: {result}")  # Output: Indices: (0, 1)
