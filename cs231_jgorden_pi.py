#!/usr/local/bin/python3

def leibniz_pi():
    """
    A generator function that yields progressively more accurate estimates
     of pi using the Leibniz formula.
    """
    sum_, denominator, sign = 0, 1, 1
    while True:
        sum_ += 4 * (sign / denominator)
        yield f"{sum_:.5f}"
        sign *= -1
        denominator += 2


def main():
    """
    Demonstrate the usage of leibniz_pi generator by printing selected
     approximations of pi with three decimal places.
    """
    num_terms = 900   # Change this value to set how many terms are generated

    for i, pi in enumerate(leibniz_pi(), start=1):
        if i <= 10:
            print(f"Term {i:3}: {float(pi):.4f}")
        elif i % 10 == 0 and i <= 90:
            print(f"Term {i:3}: {float(pi):.4f}")
        elif i % 100 == 0 and i <= num_terms:
            print(f"Term {i}: {float(pi):.4f}")
        else:
            continue
        if i >= num_terms:
            break


if __name__ == "__main__":
    main()
