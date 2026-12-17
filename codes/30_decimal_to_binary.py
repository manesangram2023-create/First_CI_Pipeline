"""Program 30: Convert a decimal integer to binary without using bin()."""


def decimal_to_binary(number):
    """Convert a non-negative integer to a binary string via repeated division by 2."""
    if number < 0:
        raise ValueError("Negative numbers are not supported")
    if number == 0:
        return "0"

    bits = []
    n = number
    while n > 0:
        bits.append(str(n % 2))
        n //= 2
    bits.reverse()
    return "".join(bits)


if __name__ == "__main__":
    num = int(input("Enter a non-negative integer: "))
    print("Binary:", decimal_to_binary(num))
