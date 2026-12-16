import os

LINE = (
    "By 2030, Grandma will video-call from her self-driving car to ask "
    "why I never visit \u2014 while it drives her right past my house."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
