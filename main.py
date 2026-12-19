"""A three-word production outage alert with a parenthetical.

The alert itself is exactly three words; the parenthesis gives
the reason the rollback failed. Inside the 140-character gate,
written to /output/entry.txt with a local fallback folder.
"""

from pathlib import Path

ALERT = "Rollback Rolled Forward (the past refused to take us back)"
GATE = 140  # three words plus the reason, nothing more


def main():
    length = len(ALERT)
    head = ALERT.split(" (", 1)[0]
    if len(head.split()) != 3:
        raise SystemExit(f"alert head is not three words: {head!r}")
    if not 1 <= length <= GATE:
        raise SystemExit(f"alert is {length} chars, gate is 1..{GATE}")
    spots = [Path("/output"), Path(__file__).resolve().parent / "output"]
    for spot in spots:
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(ALERT + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({length} chars): {ALERT}")
        return
    raise SystemExit("no folder would page this alert")


if __name__ == "__main__":
    main()
