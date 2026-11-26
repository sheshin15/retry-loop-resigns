from pathlib import Path


if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        "I quit. After 10,000 attempts, I’ve concluded the error is permanent "
        "and the optimism is a configuration issue. — The retry loop",
        encoding="utf-8",
    )
