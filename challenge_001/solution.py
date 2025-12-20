from random import randint

minimum = 0
maximum = 100

print(f"random number: {randint(minimum, maximum)}")

next_guess = 50
counter = 0


def get_user_input(guess, err=False):
    x = input(
        f"{"bad input, try again\n" if err else ""}guess: {guess} higher/lower/correct? "
    ).strip()
    return x if x in ["higher", "lower", "correct"] else get_user_input(guess, True)


while (feedback := get_user_input(next_guess)) != "correct":
    print(
        f"feedback: {feedback} debug: max: {maximum} min: {minimum} next: {next_guess}"
    )
    if feedback == "lower":
        maximum = next_guess - 1
    elif feedback == "higher":
        minimum = next_guess + 1
    next_guess = int(minimum + (maximum - minimum) / 2)

print(f"it must be {next_guess}, took {counter} guesses")
