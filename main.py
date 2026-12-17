from string import ascii_lowercase as letters


def shift():
    while True:
        try:
            return int(input("Shift: ")) % 26
        except ValueError:
            print("Enter a whole number, such as 3 or -5.")


def getkey():
    while True:
        key = input("Substitution keyword (blank for default): ").strip().lower()

        if not key:
            return "qwertyuiopasdfghjklzxcvbnm"

        if not key.isascii() or not key.isalpha():
            print("Enter letters from A to Z only.")
            continue

        new = ""

        for x in key + letters:
            if x not in new:
                new += x

        return new


def conv(msg, a, b):
    table = str.maketrans(a + a.upper(), b + b.upper())
    return msg.translate(table)


def main():
    print("Secret Message Encoder and Decoder")

    while True:
        print("\n1. Caesar\n2. Substitution\n3. Quit")
        ch = input("Choose a cipher: ").strip()

        if ch == "3":
            break

        if ch not in ("1", "2"):
            print("Choose 1, 2 or 3.")
            continue

        mode = input("Encode or decode (e/d): ").strip().lower()

        while mode not in ("e", "d"):
            mode = input("Enter e or d: ").strip().lower()

        msg = input("Message: ")

        while True:
            if ch == "1":
                n = shift()
                key = letters[n:] + letters[:n]
            else:
                key = getkey()

            if mode == "d":
                a, b = key, letters
            else:
                a, b = letters, key

            print("From:", a)
            print("To:  ", b)
            print("Result:", conv(msg, a, b))

            if ch == "2":
                break

            if input("Try another shift (y/n)? ").strip().lower() != "y":
                break


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
