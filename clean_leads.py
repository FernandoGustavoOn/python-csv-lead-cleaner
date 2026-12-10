import csv
import sys
from pathlib import Path


def clean_csv(src: Path, dst: Path) -> None:
    seen = set()
    rows_in = duplicates = invalid = 0
    kept = []

    with src.open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            rows_in += 1
            name = " ".join((row.get("name") or "").split())
            email = (row.get("email") or "").strip().lower()
            if "@" not in email or "." not in email.split("@")[-1]:
                invalid += 1
                continue
            if email in seen:
                duplicates += 1
                continue
            seen.add(email)
            kept.append({"name": name, "email": email})

    with dst.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "email"])
        writer.writeheader()
        writer.writerows(kept)

    print(f"in={rows_in} out={len(kept)} duplicates={duplicates} invalid={invalid}")


if __name__ == "__main__":
    clean_csv(Path(sys.argv[1]), Path(sys.argv[2]))
