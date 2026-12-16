"""QR code for the workshop page, shown on the pitch deck's closing slide.

Adapted from eeholmes/quarto-talk-template scripts/qr_code.py, which encodes
the deck's repo:. Here it encodes the workshop site, which is where people
should land.

Run from anywhere: python scripts/fig_qr.py [URL]
Writes slides/images/qr-workshop.svg.
"""

import sys
from pathlib import Path

import segno

URL = "https://nmfs-opensci.github.io/agent-coders-clinics/intro-to-workflows/"
OUT = Path(__file__).resolve().parents[1] / "slides" / "images" / "qr-workshop.svg"

url = sys.argv[1] if len(sys.argv) > 1 else URL
OUT.parent.mkdir(parents=True, exist_ok=True)
segno.make(url, error="m").save(OUT, scale=10, border=2, dark="#17212B", light="#FFFFFF")
print(f"wrote {OUT} for {url}")
