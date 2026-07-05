from pathlib import Path

# This helper documents how the chapter 03 vector/PVVB SVG concept figures are generated.
# The current figures are lightweight SVG teaching diagrams, kept editable as text.

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets" / "chapter03"

if __name__ == "__main__":
    print("Chapter 03 vector figures are stored in:", ASSETS)
    print("Files: vector_beam_concept.svg, vector_radial_azimuthal.svg, vector_vvb_concept.svg, pvvb_ring_radius_comparison.svg")
