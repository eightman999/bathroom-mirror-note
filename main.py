import os

MESSAGE = (
    "Good morning: the mirror has seen your dance rehearsals and has chosen, "
    "kindly, to say nothing."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
