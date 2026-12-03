def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"


def is_prime(number):
    if number <= 1:
        return False

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True


def main():
    print("===== EVEN/ODD AND PRIME NUMBER CHECKER =====")

    try:
        number = int(input("Enter an integer: "))

        print(f"{number} is an {check_even_odd(number)} number.")

        if is_prime(number):
            print(f"{number} is a Prime number.")
        else:
            print(f"{number} is Not a Prime number.")

    except ValueError:
        print("Invalid input. Please enter a whole number.")


if __name__ == "__main__":
    main()
