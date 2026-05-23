"""Collect Brazil squad source data.

Future implementation:
- Confirm the latest official Brazil national team call-up.
- Save source data to data/raw without mutation.
- Record source URL, access date, and collection notes.
"""

from __future__ import annotations

from pathlib import Path

from scripts.utils.paths import RAW_DATA_DIR


def main(output_path: Path = RAW_DATA_DIR / "brazil_latest_callup.csv") -> None:
    """Placeholder collection entrypoint.

    The first real implementation should either download a trusted source file
    or validate a manually curated CSV against the expected schema.
    """
    raise NotImplementedError(
        f"Add latest call-up collection logic, then write the raw file to {output_path}."
    )


if __name__ == "__main__":
    main()

