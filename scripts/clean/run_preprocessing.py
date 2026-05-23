"""Run the full local preprocessing workflow.

This is the command to use after replacing the sample raw CSV with verified
real-data extracts:

    python -m scripts.clean.run_preprocessing
"""

from __future__ import annotations

import logging

from scripts.analysis.export_dashboard_metrics import export_dashboard_metrics
from scripts.clean.build_player_master import (
    build_player_master,
    configure_logging,
    write_outputs,
)

LOGGER = logging.getLogger(__name__)


def main() -> None:
    """Build processed data and export dashboard-ready JSON."""
    configure_logging()
    LOGGER.info("Starting preprocessing workflow.")
    player_master, report = build_player_master()
    write_outputs(player_master, report)
    export_dashboard_metrics(player_master)
    LOGGER.info("Preprocessing workflow complete.")


if __name__ == "__main__":
    main()
