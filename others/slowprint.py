import time


def slow_print(text, delay=0.15):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()