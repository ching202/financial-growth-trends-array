def sorted_squared_growth(growth_percentages):
    """
    Given a sorted array of integers, return a new array
    containing the squares of each number, also sorted.
    """
    n = len(growth_percentages)
    result = [0] * n

    left = 0
    right = n - 1
    position = n - 1

    while left <= right:
        left_square = growth_percentages[left] ** 2
        right_square = growth_percentages[right] ** 2

        if left_square > right_square:
            result[position] = left_square
            left += 1
        else:
            result[position] = right_square
            right -= 1

        position -= 1

    return result


def main():
    example_1 = [-5, -2, 0, 3, 10]
    example_2 = [-8, -3, 2, 4, 12]

    print("Example 1 Input:", example_1)
    print("Example 1 Output:", sorted_squared_growth(example_1))

    print()

    print("Example 2 Input:", example_2)
    print("Example 2 Output:", sorted_squared_growth(example_2))


if __name__ == "__main__":
    main()