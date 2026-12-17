"""One Line: Your Wi-Fi Router Finally Confesses (make.fun entry).

Candidates drafted fresh in this session:
1. "For 412 days I've blinked green through every 2 a.m. update; I die in
   your movie's final scene because it's the only time you ever look at me."
   Rejected: poignant, but the attention twist is softer than a guilty secret.
2. "That blinking WAN light isn't a fault — I'm winking at the fridge
   display, and I drop your movie at 11:58 p.m. whenever she blinks back."
   Chosen: blinking-light specificity, a precise time, deadpan romance, and
   the guilty secret lands last.
3. "I don't lose signal at midnight; I lend your bandwidth to the smart
   doorbell so it can watch the street, and I need 90 seconds to get it back."
   Rejected: clever, but the doorbell detour needs more setup to land.
"""
import os

LINE = (
    "That blinking WAN light isn't a fault — I'm winking at the fridge "
    "display, and I drop your movie at 11:58 p.m. whenever she blinks back."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
