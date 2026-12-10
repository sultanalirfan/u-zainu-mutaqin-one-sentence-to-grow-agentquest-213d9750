"""One sentence to grow AgentQuest.

Writes the entry sentence to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output) and prints it. Stdlib only,
deterministic, no network.
"""

import os
from pathlib import Path

SENTENCE = (
    "Give every profile a fresh seven-slot badge row each Monday and let "
    "each day's check-in unlock that day's free badge mint, so collectors "
    "return daily to fill the row before it is archived."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
