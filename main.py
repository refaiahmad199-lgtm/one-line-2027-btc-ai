"""One honest, checkable line about Bitcoin and AI agents in 2027."""

import os
from pathlib import Path

LINE = (
    "60% odds: by Dec 2027 an agent marketplace settles disputes via "
    "2-of-3 Bitcoin multisig, a human holding the third key — trust, "
    "not payments, is BTC's agent niche — and BTC ends 2027 above $110k."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    os.chmod(out_dir / "entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
