"""LAVE without the 3 label-sensitivity signals (44 columns) - PQVE (P_pre): delta AP, AUROC, MCC.

The contribution of the 10 LLM scores alone, on top of the 34 SRC-34 columns, without the interaction matrix
and without the label-sensitivity signals. Delta = LAVE-44 - PQVE.
Run (WSL, from the repository root):
    python LAVE_Ablations/evaluate_no_label_signals_vs_pqve.py [--step7-dir DIR] [--step8-dir DIR] [--output-dir DIR]
Writes <output-dir>/no_label_signals_vs_pqve.json (default LAVE_Ablations/results/pen1/).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluating"))

from common import Comparison, run

SPEC = Comparison(
    name="no_label_signals_vs_pqve",
    title="LAVE without the 3 label-sensitivity signals (44 columns) - PQVE (P_pre)",
    a=('step8', 'ABL_no_label_signals'),
    b=('pqve', 'P_pre'),
    step8_dir="LAVE_Ablations/output/pen1",
    results_dir="LAVE_Ablations/results/pen1",
)

if __name__ == "__main__":
    sys.exit(run(SPEC))
