import os

LINE = (
    "I rang at 7 A.M., you hit snooze nine times and threw me across the room; "
    "this isn't an alarm anymore, it's a hostage negotiation — and I'm the hostage."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
