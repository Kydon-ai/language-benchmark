import time
import sys


def main():
    start = time.time()
    count = 0

    while True:
        count += 1
        current = time.time()

        if (current - start) * 1000 >= 1000:
            print(count)
            sys.stdout.flush()
            break

        if count % 1000 == 0:
            print(count)
            sys.stdout.flush()


if __name__ == "__main__":
    main()