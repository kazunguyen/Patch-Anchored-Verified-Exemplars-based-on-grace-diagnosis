"""LAVE-47 (no interaction products, 47 columns) - LAVE-44 (no label-sensitivity signals, 44 columns): delta AP, AUROC, MCC.

The contribution of the 3 label-sensitivity columns (B2_logodds, B2_minus_flip_logodds, B2_minus_nolabel_logodds),
with a 95% paired group-bootstrap CI. Delta = LAVE-47 - LAVE-44.
Run (WSL, from the repository root):
    python LAVE_Ablations/evaluate_no_interactions_vs_no_label_signals.py [--step7-dir DIR] [--step8-dir DIR] [--output-dir DIR]
Writes <output-dir>/no_interactions_vs_no_label_signals.json (default LAVE_Ablations/results/pen1/).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluating"))

from common import Comparison, run

SPEC = Comparison(
    name="no_interactions_vs_no_label_signals",
    title="LAVE without the 102 interaction products (47 columns) - LAVE without the 3 label-sensitivity signals (44 columns)",
    a=('step8', 'ABL_no_interaction_products'),
    b=('step8', 'ABL_no_label_signals'),
    step8_dir="LAVE_Ablations/output/pen1",
    results_dir="LAVE_Ablations/results/pen1",
)

if __name__ == "__main__":
    sys.exit(run(SPEC))
