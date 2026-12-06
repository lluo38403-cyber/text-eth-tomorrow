"""ETH tomorrow price call, sharp and short.
A price, a reason, and the level that proves me wrong.
"""
import os


def build_entry():
    price = "ETH $1,290 tomorrow"
    reason = "Bitcoin just lost the $43,000 shelf and ETH is falling faster than BTC, with the next real bid near $1,280"
    guard = "wrong if ETH reclaims $1,390"
    return f"{price}: {reason}; {guard}."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
