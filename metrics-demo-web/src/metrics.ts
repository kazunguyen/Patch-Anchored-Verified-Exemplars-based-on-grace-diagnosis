export interface ConfusionStats {
  tp: number;
  fp: number;
  tn: number;
  fn: number;
  precision: number;
  recall: number;
  fpr: number;
  f1: number;
  mcc: number;
}

export interface CurvePoint {
  x: number;
  y: number;
}

export interface MccPoint {
  tau: number;
  mcc: number;
}

export interface ModelEvaluation {
  auroc: number;
  ap: number;
  rocCurve: CurvePoint[];
  prCurve: CurvePoint[];
  mccCurve: MccPoint[];
  sortedLabels: number[];
  sortedScores: number[];
}

export function computeConfusion(y: number[], scores: number[], tau: number): ConfusionStats {
  let tp = 0;
  let fp = 0;
  let tn = 0;
  let fn = 0;
  for (let i = 0; i < y.length; i++) {
    const pred = scores[i] >= tau ? 1 : 0;
    if (y[i] === 1 && pred === 1) tp++;
    else if (y[i] === 0 && pred === 1) fp++;
    else if (y[i] === 0 && pred === 0) tn++;
    else fn++;
  }
  const precision = tp + fp > 0 ? tp / (tp + fp) : 0;
  const recall = tp + fn > 0 ? tp / (tp + fn) : 0;
  const fpr = fp + tn > 0 ? fp / (fp + tn) : 0;
  const f1 = precision + recall > 0 ? (2 * precision * recall) / (precision + recall) : 0;
  const denom = Math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn));
  const mcc = denom > 0 ? (tp * tn - fp * fn) / denom : 0;
  return { tp, fp, tn, fn, precision, recall, fpr, f1, mcc };
}

export function evaluateModel(y: number[], scores: number[]): ModelEvaluation {
  const n = y.length;
  const indices = Array.from({ length: n }, (_, i) => i);
  indices.sort((a, b) => scores[b] - scores[a]);

  const sortedLabels = indices.map((i) => y[i]);
  const sortedScores = indices.map((i) => scores[i]);

  let totalPos = 0;
  for (let i = 0; i < n; i++) totalPos += y[i];
  const totalNeg = n - totalPos;

  const rocCurve: CurvePoint[] = [{ x: 0, y: 0 }];
  const prCurve: CurvePoint[] = [];

  let tp = 0;
  let fp = 0;
  let i = 0;
  let ap = 0;
  let prevRecall = 0;

  while (i < n) {
    const currentScore = sortedScores[i];
    while (i < n && sortedScores[i] === currentScore) {
      if (sortedLabels[i] === 1) tp++;
      else fp++;
      i++;
    }
    const tpr = totalPos > 0 ? tp / totalPos : 0;
    const fpr = totalNeg > 0 ? fp / totalNeg : 0;
    const precision = tp + fp > 0 ? tp / (tp + fp) : 1;

    rocCurve.push({ x: fpr, y: tpr });
    prCurve.push({ x: tpr, y: precision });
    ap += (tpr - prevRecall) * precision;
    prevRecall = tpr;
  }

  // Prepend (0, 1) to PR curve for visual completeness (matches sklearn step plot)
  const fullPrCurve: CurvePoint[] = [{ x: 0, y: 1 }, ...prCurve];

  // Trapezoidal AUROC
  let auroc = 0;
  for (let k = 1; k < rocCurve.length; k++) {
    auroc += ((rocCurve[k].x - rocCurve[k - 1].x) * (rocCurve[k].y + rocCurve[k - 1].y)) / 2;
  }

  // Downsample curves for fast crisp SVG rendering (keep ~240 points)
  const downsample = (pts: CurvePoint[], maxPts = 240): CurvePoint[] => {
    if (pts.length <= maxPts) return pts;
    const out: CurvePoint[] = [pts[0]];
    const step = (pts.length - 1) / (maxPts - 1);
    for (let k = 1; k < maxPts - 1; k++) {
      out.push(pts[Math.round(k * step)]);
    }
    out.push(pts[pts.length - 1]);
    return out;
  };

  // MCC curve over 0.01..0.99
  const mccCurve: MccPoint[] = [];
  for (let tInt = 1; tInt <= 99; tInt++) {
    const tau = tInt / 100;
    const stats = computeConfusion(y, scores, tau);
    mccCurve.push({ tau, mcc: stats.mcc });
  }

  return {
    auroc,
    ap,
    rocCurve: downsample(rocCurve),
    prCurve: downsample(fullPrCurve),
    mccCurve,
    sortedLabels,
    sortedScores,
  };
}
