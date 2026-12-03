import os

LINE = "One star. He shoved me off the keyboard during his video call, then blamed the typo on me. I was the meeting."

def main():
    if len(LINE) > 129:
        raise SystemExit("entry over the 130-character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
