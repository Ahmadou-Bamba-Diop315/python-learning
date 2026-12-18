def calculate_square_root(number):
    if number < 0:
        raise ValueError('Cannot calculate square root of negative number')
    return number ** 0.5

try:
    result = calculate_square_root(-4)
except ValueError as e:
    print(f'Invalid input: {e}')