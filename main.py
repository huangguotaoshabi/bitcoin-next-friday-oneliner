import os


LINE = "$47,385 Dec 18 08:00 UTC: Thu BoE/ECB/BoJ hikes and Fri quad witching force de-risking; only a pre-Thu reclaim of $50,500 invalidates it."

if not 1 <= len(LINE) <= 160:
    raise ValueError("LINE must be between 1 and 160 characters.")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as output_file:
        output_file.write(LINE)

    os.chmod(output_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
