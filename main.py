import os

MESSAGE = (
    "Reminder: the person in this mirror is responsible for "
    "the haircut and the life choices."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
