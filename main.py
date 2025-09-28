import random

separator = "-" * 40
number_of_digits = 4
def welcome():
    print("Hi there!")
    print(separator)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print(separator)

def generate_secret_number() -> list:
    """
    Generates a number to be guessed by the player.
    """
    number = list()
    first_digit = random.randint(1, 9)
    number.append(first_digit)
    while len(number) < number_of_digits:
        digit = random.randint(0, 9)
        if digit not in number:
            number.append(digit)
    return number

def check_input(guess: int) -> bool:
    """
    Checks whether the input matches requirements:
    - is a number
    - has four digits
    - does not begin with zero
    - each digit is unique
    """
    if not guess.isdigit():
        print("Please enter a number.")
        return False
    if not len(guess) == number_of_digits:
        print("Please enter a four-digit number.")
        return False
    if guess[0] == "0":
        print("The first digit cannot be zero.")
        return False
    if not len(set(guess)) == number_of_digits:
        print("All numbers must be unique.")
        return False
    return True

def count_bulls_and_cows(secret_number: list, guess: int) -> int:
    """
    Counts bulls and cows player's guess:
    - bulls: digit is correct and at correct position
    - cows: digit is correct, but at incorrect position
    """
    numbers = list(guess)
    bulls = 0
    cows = 0
    i = 0

    for number in numbers:
        if int(number) == (secret_number[i]):
            bulls += 1
        elif int(number) in secret_number:
            cows += 1
        i += 1
    return bulls, cows

def singular_or_plural(count: int, word: str) -> str:
    """
    Defines singular or plural in printing bulls and cows.
    """
    return f"{count} {word}" + ("" if count == 1 else "s")

def main():
    welcome()
    secret_number = generate_secret_number()
    #uncomment for easier testing
    #print(secret_number)
    attempts = 0

    while True:
        guess = input("Enter a number: \n")
        attempts += 1
        
        if not check_input(guess):
            continue

        bulls, cows = count_bulls_and_cows(secret_number, guess)

        if bulls == 4:
            print(separator)
            print(f'Correct, you\'ve guessed the right number in {attempts} guess{"es" if attempts > 1 else ""}!')
            print(separator)
            print("That\'s amazing!")
            break
        else:
            print(f"{singular_or_plural(bulls, 'bull')}, {singular_or_plural(cows, 'cow')}")

if __name__ == "__main__":
    main()

