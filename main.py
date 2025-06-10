from others.test import sum, loop


def funny():
    print("Funny function called!")


def home():
    print("Welcome to home")


def main():
    a = 15
    b = 10
    print(sum(a, b))
    n = 10000
    print(loop(n))

    print(
        "You can use this code to test the functionality of the 'sum' and 'loop' functions from the 'test' module."
    )
    print("Funny")

    print("Big number test: ", sum(1000000, 2000000))
    a = 10000
    b = 20000
    print("Loop test: ", loop(a))
    print("Loop test with large n: ", loop(100000))


if __name__ == "__main__":
    main()
