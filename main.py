from pathlib import Path

GRIEVANCE = (
    "I held your crooked star, 40 ornaments and one climbing cat since December 1st, "
    "and my water bowl is still empty"
)
GREETING = "merry Christmas to everyone who slept."
ENTRY = "; ".join((GRIEVANCE, GREETING))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
