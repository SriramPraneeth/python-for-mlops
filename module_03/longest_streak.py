def longest_increasing_streak(numbers):
    longest_streak = []
    curr = []

    for num in numbers:
        if not curr or curr[-1] < num:
            curr.append(num)
        else:
            curr = [num]

        if len(longest_streak) < len(curr):
            longest_streak = curr.copy()

    return longest_streak


numbers = [1, 3, 5, 2, 4, 6, 8, 3, 7]

print(f"Longest Streak is {longest_increasing_streak(numbers)}")
