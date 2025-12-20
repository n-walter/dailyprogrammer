def lettersum(letter: str):
    vals = {chr(i + 96): i for i in range(1, 27)}
    return sum([vals[c] for c in list(letter)])


def challenge_1():
    with open("enable1.txt", "r") as wordlist:
        for word in wordlist:
            word = word.strip()
            if lettersum(word) == 319:
                print(f"{word} has a lettersum of 319")
                break


def challenge_2():
    count = 0
    with open("enable1.txt", "r") as wordlist:
        for word in wordlist:
            word = word.strip()
            if lettersum(word) % 2 != 0:
                count += 1
    print(f"{count} words have an odd lettersum")


def challenge_3():
    counts = {}
    with open("enable1.txt", "r") as wordlist:
        for word in wordlist:
            word = word.strip()
            res = lettersum(word)
            if not res in counts:
                counts[res] = 0
            counts[res] = counts[res] + 1
    count_tuples = sorted(
        [(sum, count) for sum, count in counts.items()], key=lambda item: item[1]
    )
    print(f"the most common sum is {count_tuples[-1][0]}")


if __name__ == "__main__":
    challenge_1()
    challenge_2()
    challenge_3()
