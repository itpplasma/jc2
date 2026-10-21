#!/usr/bin/env python3
"""Read primary PDFs in memory; persist only hashes and own audit metadata."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import urllib.request

HERE = Path(__file__).resolve().parent
URL = "https://link.springer.com/content/pdf/10.1007/BF02675082.pdf"


def main():
    # No PDF, cache or temporary file is written by this program.
    with urllib.request.urlopen(URL, timeout=30) as response:
        raw = response.read()
        final_url = response.url
        content_type = response.headers.get("Content-Type")
    if not raw.startswith(b"%PDF"):
        raise ValueError("Primary URL returned a non-PDF response")
    process = subprocess.run(
        ["pdftotext", "-layout", "-", "-"], input=raw,
        capture_output=True, check=True,
    )
    pages = process.stdout.decode("utf-8").split("\f")
    if not pages[-1].strip():
        pages.pop()
    first = re.sub(r"\s+", " ", pages[0])
    # These checks locate a statement; they do not prove a literature theorem.
    normalized = first.lower()
    tests = {
        "publisher_pdf": raw.startswith(b"%PDF"),
        "four_pages": len(pages) == 4,
        "author_on_page_one": "domrina" in normalized,
        "theorem_on_page_one": "theorem" in normalized,
        "topological_degree_on_page_one": "topological degree" in normalized,
        "degree_four_on_page_one": "degree 4" in normalized,
        "nonzero_constant_on_page_one": "nonzero constant" in normalized,
        "dicritical_reduction_on_page_one": "two dicritical" in normalized,
        "printed_page_386": "386" in first,
    }
    if not all(tests.values()):
        raise AssertionError(tests)
    record = {
        "status": "VERIFIED primary statement location and version, not full-proof audit",
        "url": URL, "final_url": final_url, "content_type": content_type,
        "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
        "pdf_pages": len(pages), "printed_pages": "386-389",
        "theorem_page": 386, "read_depth": "opening theorem, definition of degree, first proposition",
        "doi": "10.1007/BF02675082", "tests": tests,
        "statement_paraphrase": "A polynomial self-map of the complex affine plane with generic fibre cardinality four cannot have nonzero constant Jacobian.",
        "scope": "No hypothesis on number of dicriticals, polynomial degree or genericity of coefficients.",
        "companion": {
            "doi": "10.1070/IM2000v064n01ABEH000273",
            "url": "https://www.mathnet.ru/eng/im273",
            "printed_pages": "1-33", "theorem_page": 1,
            "fresh_read": "Math-Net publisher abstract only; full PDF retrieval timed out",
            "prior_theorem_read": "AUDIT-DOM00-T1 and archived packets, cited in result.md",
        },
    }
    (HERE / "source-audit.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
