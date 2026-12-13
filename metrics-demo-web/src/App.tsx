import { useMemo, useState } from 'react';
import B3PoolPage from './B3PoolPage';
import rawData from './data/thesis_metrics_data.json';
import { computeConfusion, evaluateModel, type CurvePoint, type MccPoint } from './metrics';

type DatasetKey = 'devign' | 'reveal';
type ModelKey = 'LAVE' | 'PQVE' | 'LAVE_47' | 'SUP_LR' | 'B2' | 'B0';

interface DatasetEntry {
  label: string;
  n: number;
  positives: number;
  y: number[];
  models: Record<ModelKey, { tau: number; scores: number[] }>;
}

const DATA = rawData as { datasets: Record<DatasetKey, DatasetEntry> };

const MODEL_LABELS: Record<ModelKey, string> = {
  LAVE: 'LAVE (149 biến)',
  LAVE_47: 'LAVE-47 (47 biến, bỏ 102 tích)',
  PQVE: 'PQVE (34 biến nền mã nguồn)',
  SUP_LR: 'SUP-LR (LR trên CodeT5)',
  B2: 'B2 (GRACE + CPG + 1 ví dụ)',
  B0: 'B0 (Qwen chỉ nhận mã nguồn)',
};

const MODEL_KEYS: ModelKey[] = ['LAVE', 'PQVE', 'LAVE_47', 'SUP_LR', 'B2', 'B0'];

const fmt = (v: number, digits = 4) => v.toFixed(digits).replace('.', ',');
const fmtSigned = (v: number, digits = 4) =>
  `${v >= 0 ? '+' : '−'}${Math.abs(v).toFixed(digits).replace('.', ',')}`;

function toSvgPath(points: CurvePoint[], w: number, h: number, pad: number): string {
  const innerW = w - pad * 2;
  const innerH = h - pad * 2;
  return points
    .map((pt, idx) => {
      const sx = pad + pt.x * innerW;
      const sy = pad + (1 - pt.y) * innerH;
      return `${idx === 0 ? 'M' : 'L'}${sx.toFixed(1)},${sy.toFixed(1)}`;
    })
    .join(' ');
}

function toAreaPath(points: CurvePoint[], w: number, h: number, pad: number): string {
  if (points.length === 0) return '';
  const innerW = w - pad * 2;
  const innerH = h - pad * 2;
  const line = toSvgPath(points, w, h, pad);
  const lastX = pad + points[points.length - 1].x * innerW;
  const firstX = pad + points[0].x * innerW;
  const baseY = pad + innerH;
  return `${line} L${lastX.toFixed(1)},${baseY.toFixed(1)} L${firstX.toFixed(1)},${baseY.toFixed(1)} Z`;
}

function mccToPath(points: MccPoint[], w: number, h: number, pad: number): string {
  const innerW = w - pad * 2;
  const innerH = h - pad * 2;
  return points
    .map((pt, idx) => {
      const sx = pad + pt.tau * innerW;
      const clamped = Math.max(-0.2, Math.min(0.6, pt.mcc));
      const normY = (clamped - -0.2) / 0.8;
      const sy = pad + (1 - normY) * innerH;
      return `${idx === 0 ? 'M' : 'L'}${sx.toFixed(1)},${sy.toFixed(1)}`;
    })
    .join(' ');
}

export default function App() {
  const [activePage, setActivePage] = useState<'metrics' | 'b3'>('metrics');
  const [dataset, setDataset] = useState<DatasetKey>('reveal');
  const [modelA, setModelA] = useState<ModelKey>('LAVE');
  const [modelB, setModelB] = useState<ModelKey>('PQVE');
  const [lockMode, setLockMode] = useState<boolean>(true);
  const [sharedTau, setSharedTau] = useState<number>(0.2);

  const ds = DATA.datasets[dataset];
  const baseRate = ds.positives / ds.n;

  const evalA = useMemo(
    () => evaluateModel(ds.y, ds.models[modelA].scores),
    [ds, modelA]
  );
  const evalB = useMemo(
    () => evaluateModel(ds.y, ds.models[modelB].scores),
    [ds, modelB]
  );

  const tauA = lockMode ? ds.models[modelA].tau : sharedTau;
  const tauB = lockMode ? ds.models[modelB].tau : sharedTau;

  const confA = useMemo(
    () => computeConfusion(ds.y, ds.models[modelA].scores, tauA),
    [ds, modelA, tauA]
  );
  const confB = useMemo(
    () => computeConfusion(ds.y, ds.models[modelB].scores, tauB),
    [ds, modelB, tauB]
  );

  const applyPreset = (
    targetDs: DatasetKey,
    a: ModelKey,
    b: ModelKey,
    useLocked = true
  ) => {
    setDataset(targetDs);
    setModelA(a);
    setModelB(b);
    setLockMode(useLocked);
    setSharedTau(DATA.datasets[targetDs].models[a].tau);
  };

  // Ranked 100-bin strip for Model A
  const rankedBins = useMemo(() => {
    const numBins = 80;
    const n = evalA.sortedLabels.length;
    const bins: { posRate: number; count: number; minScore: number; maxScore: number }[] = [];
    let cutBin = numBins;
    for (let b = 0; b < numBins; b++) {
      const start = Math.floor((b * n) / numBins);
      const end = Math.floor(((b + 1) * n) / numBins);
      let pos = 0;
      for (let i = start; i < end; i++) pos += evalA.sortedLabels[i];
      const maxS = evalA.sortedScores[start];
      const minS = evalA.sortedScores[Math.max(start, end - 1)];
      if (cutBin === numBins && minS < tauA) {
        cutBin = b;
      }
      bins.push({
        posRate: end > start ? pos / (end - start) : 0,
        count: end - start,
        minScore: minS,
        maxScore: maxS,
      });
    }
    return { bins, cutBin };
  }, [evalA, tauA]);

  const W = 360;
  const H = 260;
  const PAD = 34;
  const innerW = W - PAD * 2;
  const innerH = H - PAD * 2;

  const mccY = (mcc: number) => {
    const clamped = Math.max(-0.2, Math.min(0.6, mcc));
    return PAD + (1 - (clamped + 0.2) / 0.8) * innerH;
  };

  return (
    <div className="container">
      <nav className="top-nav">
        <button
          className={`nav-tab ${activePage === 'metrics' ? 'active' : ''}`}
          onClick={() => setActivePage('metrics')}
        >
          1. Trực quan hóa AUROC, AP &amp; MCC
        </button>
        <button
          className={`nav-tab ${activePage === 'b3' ? 'active' : ''}`}
          onClick={() => setActivePage('b3')}
        >
          2. Quy trình Pool B3, Prompt mẫu &amp; 328 cặp đối lập
        </button>
      </nav>

      {activePage === 'b3' ? (
        <B3PoolPage />
      ) : (
        <>
      <header className="header">
        <div className="header-top">
          <div>
            <div className="badge-row">
              <span className="badge">Dữ liệu thực nghiệm khóa luận LAVE</span>
              <span className="badge neutral">
                Split test: Devign (2.732 hàm) · ReVeal (2.274 hàm)
              </span>
            </div>
            <h1>Trực quan hóa sự khác biệt giữa AUROC, AP và MCC</h1>
            <p className="subtitle">
              Kéo thanh ngưỡng <code>τ</code> để quan sát: <strong>AUROC</strong> và{' '}
              <strong>AP</strong> hoàn toàn đứng yên (độc lập ngưỡng), trong khi{' '}
              <strong>MCC</strong> và ma trận nhầm lẫn thay đổi trực tiếp theo điểm cắt.
            </p>
          </div>
        </div>

        <div className="presets">
          <span className="presets-label">Kịch bản demo nhanh:</span>
          <button
            className={`btn ${dataset === 'reveal' && modelA === 'LAVE' && modelB === 'PQVE' ? 'active' : ''}`}
            onClick={() => applyPreset('reveal', 'LAVE', 'PQVE', true)}
          >
            1. LAVE vs PQVE (ReVeal · mất cân bằng 10,1%)
          </button>
          <button
            className={`btn ${dataset === 'devign' && modelA === 'LAVE' && modelB === 'PQVE' ? 'active' : ''}`}
            onClick={() => applyPreset('devign', 'LAVE', 'PQVE', true)}
          >
            2. LAVE vs PQVE (Devign · gần cân bằng 45,9%)
          </button>
          <button
            className={`btn ${dataset === 'reveal' && modelA === 'LAVE' && modelB === 'B2' ? 'active' : ''}`}
            onClick={() => applyPreset('reveal', 'LAVE', 'B2', true)}
          >
            3. Bẫy mất cân bằng: B2 trên ReVeal
          </button>
          <button
            className={`btn ${dataset === 'reveal' && modelA === 'LAVE' && modelB === 'LAVE_47' ? 'active' : ''}`}
            onClick={() => applyPreset('reveal', 'LAVE', 'LAVE_47', true)}
          >
            4. Vai trò 102 tích: LAVE vs LAVE-47 (ReVeal)
          </button>
        </div>
      </header>

      <section className="controls-panel">
        <div className="control-group">
          <label htmlFor="ds-select">Tập dữ liệu test</label>
          <select
            id="ds-select"
            value={dataset}
            onChange={(e) => {
              const nextDs = e.target.value as DatasetKey;
              setDataset(nextDs);
              setSharedTau(DATA.datasets[nextDs].models[modelA].tau);
            }}
          >
            <option value="reveal">{DATA.datasets.reveal.label}</option>
            <option value="devign">{DATA.datasets.devign.label}</option>
          </select>
        </div>

        <div className="control-group">
          <label htmlFor="ma-select">Mô hình A (xanh lá)</label>
          <select
            id="ma-select"
            value={modelA}
            onChange={(e) => setModelA(e.target.value as ModelKey)}
          >
            {MODEL_KEYS.map((k) => (
              <option key={k} value={k}>
                {MODEL_LABELS[k]}
              </option>
            ))}
          </select>
        </div>

        <div className="control-group">
          <label htmlFor="mb-select">Mô hình B đối chứng (cam/xám)</label>
          <select
            id="mb-select"
            value={modelB}
            onChange={(e) => setModelB(e.target.value as ModelKey)}
          >
            {MODEL_KEYS.map((k) => (
              <option key={k} value={k}>
                {MODEL_LABELS[k]}
              </option>
            ))}
          </select>
        </div>

        <div className="control-group">
          <label htmlFor="tau-slider">
            Ngưỡng phân loại τ {lockMode ? '(đang khóa theo Validation)' : '(kéo tự do)'}
          </label>
          <div className="slider-row">
            <input
              id="tau-slider"
              type="range"
              min={0.01}
              max={0.99}
              step={0.01}
              value={lockMode ? tauA : sharedTau}
              onChange={(e) => {
                setLockMode(false);
                setSharedTau(parseFloat(e.target.value));
              }}
            />
            <span className="tau-pill">{fmt(tauA, 2)}</span>
          </div>
          <label className="checkbox-row">
            <input
              type="checkbox"
              checked={lockMode}
              onChange={(e) => {
                setLockMode(e.target.checked);
                if (!e.target.checked) setSharedTau(ds.models[modelA].tau);
              }}
            />
            Khóa ngưỡng tối ưu MCC trên validation (A: {fmt(ds.models[modelA].tau, 2)}, B:{' '}
            {fmt(ds.models[modelB].tau, 2)})
          </label>
        </div>
      </section>

      <section className="summary-grid">
        <div className="metric-card">
          <div className="metric-card-header">
            <span className="metric-title">AUROC (Chỉ số chính)</span>
            <span className="metric-tag">Độc lập ngưỡng τ</span>
          </div>
          <div className="metric-values">
            <span className="val-main">{fmt(evalA.auroc)}</span>
            <span className="val-sub">vs {fmt(evalB.auroc)}</span>
            <span
              className={`val-delta ${evalA.auroc - evalB.auroc >= 0 ? 'pos' : 'neg'}`}
            >
              Δ {fmtSigned(evalA.auroc - evalB.auroc)}
            </span>
          </div>
          <p className="metric-desc">
            Xác suất một hàm có lỗ hổng được chấm điểm cao hơn một hàm an toàn. Không đổi khi
            tỷ lệ lớp thay đổi và không đổi khi kéo τ.
          </p>
        </div>

        <div className="metric-card">
          <div className="metric-card-header">
            <span className="metric-title">AP (Average Precision)</span>
            <span className="metric-tag">Độc lập ngưỡng τ</span>
          </div>
          <div className="metric-values">
            <span className="val-main">{fmt(evalA.ap)}</span>
            <span className="val-sub">vs {fmt(evalB.ap)}</span>
            <span className={`val-delta ${evalA.ap - evalB.ap >= 0 ? 'pos' : 'neg'}`}>
              Δ {fmtSigned(evalA.ap - evalB.ap)}
            </span>
          </div>
          <p className="metric-desc">
            Đo độ tinh sạch vùng đầu bảng xếp hạng lớp dương. Mốc ngẫu nhiên bằng tỷ lệ lỗi{' '}
            <code>{fmt(baseRate, 3)}</code> trên {dataset === 'reveal' ? 'ReVeal' : 'Devign'}.
          </p>
        </div>

        <div className="metric-card">
          <div className="metric-card-header">
            <span className="metric-title">MCC (Chỉ số phụ tại τ)</span>
            <span className="metric-tag threshold-dep">Phụ thuộc ngưỡng τ</span>
          </div>
          <div className="metric-values">
            <span className="val-main">{fmt(confA.mcc)}</span>
            <span className="val-sub">vs {fmt(confB.mcc)}</span>
            <span className={`val-delta ${confA.mcc - confB.mcc >= 0 ? 'pos' : 'neg'}`}>
              Δ {fmtSigned(confA.mcc - confB.mcc)}
            </span>
          </div>
          <p className="metric-desc">
            Hệ số tương quan trên cả 4 ô TP, FP, TN, FN tại ngưỡng cắt τ. Phạt nặng nếu báo giả
            nhiều hoặc bỏ sót cả một lớp.
          </p>
        </div>
      </section>

      <section className="charts-grid">
        {/* ROC Curve */}
        <div className="chart-card">
          <h2>1. Đường cong ROC (Diện tích = AUROC)</h2>
          <p className="chart-sub">
            Trục ngang: FPR (tỷ lệ báo giả trên lớp an toàn) · Trục dọc: TPR (Recall)
          </p>
          <svg viewBox={`0 0 ${W} ${H}`} width="100%">
            <rect x={PAD} y={PAD} width={innerW} height={innerH} fill="#f8fafc" stroke="#cbd5e1" />
            {[0.25, 0.5, 0.75].map((g) => (
              <g key={g}>
                <line
                  x1={PAD + g * innerW}
                  y1={PAD}
                  x2={PAD + g * innerW}
                  y2={PAD + innerH}
                  stroke="#e2e8f0"
                  strokeDasharray="3,3"
                />
                <line
                  x1={PAD}
                  y1={PAD + (1 - g) * innerH}
                  x2={PAD + innerW}
                  y2={PAD + (1 - g) * innerH}
                  stroke="#e2e8f0"
                  strokeDasharray="3,3"
                />
              </g>
            ))}
            <line
              x1={PAD}
              y1={PAD + innerH}
              x2={PAD + innerW}
              y2={PAD}
              stroke="#94a3b8"
              strokeDasharray="5,4"
              strokeWidth={1.5}
            />
            <path d={toAreaPath(evalA.rocCurve, W, H, PAD)} fill="rgba(21, 128, 61, 0.12)" />
            <path
              d={toSvgPath(evalB.rocCurve, W, H, PAD)}
              fill="none"
              stroke="#d97706"
              strokeWidth={2}
              strokeDasharray="5,3"
            />
            <path
              d={toSvgPath(evalA.rocCurve, W, H, PAD)}
              fill="none"
              stroke="#15803d"
              strokeWidth={2.5}
            />
            {/* Operating points */}
            <circle
              cx={PAD + confB.fpr * innerW}
              cy={PAD + (1 - confB.recall) * innerH}
              r={5}
              fill="#d97706"
              stroke="#ffffff"
              strokeWidth={1.5}
            />
            <circle
              cx={PAD + confA.fpr * innerW}
              cy={PAD + (1 - confA.recall) * innerH}
              r={5.5}
              fill="#15803d"
              stroke="#ffffff"
              strokeWidth={1.5}
            />
            <text x={PAD} y={H - 10} fontSize="10" fill="#475569">0,0</text>
            <text x={PAD + innerW - 14} y={H - 10} fontSize="10" fill="#475569">1,0</text>
            <text x={8} y={PAD + 6} fontSize="10" fill="#475569">1,0</text>
            <text x={8} y={PAD + innerH} fontSize="10" fill="#475569">0,0</text>
          </svg>
          <div className="legend">
            <span className="legend-item">
              <span className="swatch" style={{ background: '#15803d' }} />
              {modelA}: {fmt(evalA.auroc)}
            </span>
            <span className="legend-item">
              <span className="swatch" style={{ background: '#d97706' }} />
              {modelB}: {fmt(evalB.auroc)}
            </span>
            <span className="legend-item">Chấm tròn: điểm tại τ</span>
          </div>
        </div>

        {/* PR Curve */}
        <div className="chart-card">
          <h2>2. Đường cong Precision–Recall (Diện tích = AP)</h2>
          <p className="chart-sub">
            Trục ngang: Recall · Trục dọc: Precision (đường đứt ngang = mốc ngẫu nhiên{' '}
            {fmt(baseRate, 3)})
          </p>
          <svg viewBox={`0 0 ${W} ${H}`} width="100%">
            <rect x={PAD} y={PAD} width={innerW} height={innerH} fill="#f8fafc" stroke="#cbd5e1" />
            {[0.25, 0.5, 0.75].map((g) => (
              <g key={g}>
                <line
                  x1={PAD + g * innerW}
                  y1={PAD}
                  x2={PAD + g * innerW}
                  y2={PAD + innerH}
                  stroke="#e2e8f0"
                  strokeDasharray="3,3"
                />
                <line
                  x1={PAD}
                  y1={PAD + (1 - g) * innerH}
                  x2={PAD + innerW}
                  y2={PAD + (1 - g) * innerH}
                  stroke="#e2e8f0"
                  strokeDasharray="3,3"
                />
              </g>
            ))}
            <line
              x1={PAD}
              y1={PAD + (1 - baseRate) * innerH}
              x2={PAD + innerW}
              y2={PAD + (1 - baseRate) * innerH}
              stroke="#94a3b8"
              strokeDasharray="5,4"
              strokeWidth={1.5}
            />
            <path d={toAreaPath(evalA.prCurve, W, H, PAD)} fill="rgba(15, 61, 110, 0.12)" />
            <path
              d={toSvgPath(evalB.prCurve, W, H, PAD)}
              fill="none"
              stroke="#d97706"
              strokeWidth={2}
              strokeDasharray="5,3"
            />
            <path
              d={toSvgPath(evalA.prCurve, W, H, PAD)}
              fill="none"
              stroke="#0f3d6e"
              strokeWidth={2.5}
            />
            <circle
              cx={PAD + confB.recall * innerW}
              cy={PAD + (1 - confB.precision) * innerH}
              r={5}
              fill="#d97706"
              stroke="#ffffff"
              strokeWidth={1.5}
            />
            <circle
              cx={PAD + confA.recall * innerW}
              cy={PAD + (1 - confA.precision) * innerH}
              r={5.5}
              fill="#0f3d6e"
              stroke="#ffffff"
              strokeWidth={1.5}
            />
            <text x={PAD} y={H - 10} fontSize="10" fill="#475569">0,0</text>
            <text x={PAD + innerW - 14} y={H - 10} fontSize="10" fill="#475569">1,0</text>
            <text x={8} y={PAD + 6} fontSize="10" fill="#475569">1,0</text>
            <text x={8} y={PAD + innerH} fontSize="10" fill="#475569">0,0</text>
          </svg>
          <div className="legend">
            <span className="legend-item">
              <span className="swatch" style={{ background: '#0f3d6e' }} />
              {modelA}: {fmt(evalA.ap)}
            </span>
            <span className="legend-item">
              <span className="swatch" style={{ background: '#d97706' }} />
              {modelB}: {fmt(evalB.ap)}
            </span>
            <span className="legend-item">Nét đứt: ngẫu nhiên ({fmt(baseRate, 3)})</span>
          </div>
        </div>

        {/* MCC vs Threshold */}
        <div className="chart-card">
          <h2>3. Biến thiên MCC theo ngưỡng τ</h2>
          <p className="chart-sub">
            Trục ngang: ngưỡng τ ∈ [0,01; 0,99] · Trục dọc: MCC ∈ [−0,2; 0,6]
          </p>
          <svg viewBox={`0 0 ${W} ${H}`} width="100%">
            <rect x={PAD} y={PAD} width={innerW} height={innerH} fill="#f8fafc" stroke="#cbd5e1" />
            {[0, 0.2, 0.4].map((v) => (
              <line
                key={v}
                x1={PAD}
                y1={mccY(v)}
                x2={PAD + innerW}
                y2={mccY(v)}
                stroke={v === 0 ? '#94a3b8' : '#e2e8f0'}
                strokeDasharray={v === 0 ? '4,4' : '3,3'}
              />
            ))}
            {/* Current tau vertical line for A */}
            <line
              x1={PAD + tauA * innerW}
              y1={PAD}
              x2={PAD + tauA * innerW}
              y2={PAD + innerH}
              stroke="#15803d"
              strokeWidth={1.5}
              strokeDasharray="3,3"
            />
            <path
              d={mccToPath(evalB.mccCurve, W, H, PAD)}
              fill="none"
              stroke="#d97706"
              strokeWidth={2}
              strokeDasharray="5,3"
            />
            <path
              d={mccToPath(evalA.mccCurve, W, H, PAD)}
              fill="none"
              stroke="#15803d"
              strokeWidth={2.5}
            />
            <circle
              cx={PAD + tauB * innerW}
              cy={mccY(confB.mcc)}
              r={5}
              fill="#d97706"
              stroke="#ffffff"
              strokeWidth={1.5}
            />
            <circle
              cx={PAD + tauA * innerW}
              cy={mccY(confA.mcc)}
              r={5.5}
              fill="#15803d"
              stroke="#ffffff"
              strokeWidth={1.5}
            />
            <text x={PAD} y={H - 10} fontSize="10" fill="#475569">0,0</text>
            <text x={PAD + innerW - 14} y={H - 10} fontSize="10" fill="#475569">1,0</text>
            <text x={6} y={mccY(0.4) + 3} fontSize="10" fill="#475569">0,4</text>
            <text x={6} y={mccY(0.2) + 3} fontSize="10" fill="#475569">0,2</text>
            <text x={6} y={mccY(0) + 3} fontSize="10" fill="#475569">0,0</text>
          </svg>
          <div className="legend">
            <span className="legend-item">
              <span className="swatch" style={{ background: '#15803d' }} />
              {modelA} (τ={fmt(tauA, 2)}): {fmt(confA.mcc)}
            </span>
            <span className="legend-item">
              <span className="swatch" style={{ background: '#d97706' }} />
              {modelB} (τ={fmt(tauB, 2)}): {fmt(confB.mcc)}
            </span>
          </div>
        </div>
      </section>

      <section className="bottom-grid">
        <div className="panel">
          <h2>Ma trận nhầm lẫn tại ngưỡng đang chọn</h2>
          <p className="panel-note">
            So sánh trực tiếp 4 ô quyết định nhị phân khi cắt ở ngưỡng τ. Kéo thanh trượt τ ở trên
            để thấy sự đánh đổi giữa TP và FP.
          </p>
          <div className="cm-grid">
            {[
              { name: modelA, tau: tauA, c: confA, color: '#15803d' },
              { name: modelB, tau: tauB, c: confB, color: '#d97706' },
            ].map((item) => (
              <div className="cm-box" key={item.name}>
                <div className="cm-title">
                  <span style={{ color: item.color }}>{item.name}</span>
                  <span>τ = {fmt(item.tau, 2)}</span>
                </div>
                <table className="cm-table">
                  <thead>
                    <tr>
                      <th />
                      <th>Đoán Lỗi</th>
                      <th>Đoán An toàn</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr>
                      <th>Thật: Lỗi</th>
                      <td className="cell-tp">TP: {item.c.tp}</td>
                      <td className="cell-fn">FN: {item.c.fn}</td>
                    </tr>
                    <tr>
                      <th>Thật: An toàn</th>
                      <td className="cell-fp">FP: {item.c.fp}</td>
                      <td className="cell-tn">TN: {item.c.tn}</td>
                    </tr>
                  </tbody>
                </table>
                <div className="cm-stats">
                  <div className="cm-stat">
                    <span>Precision</span>
                    <strong>{fmt(item.c.precision)}</strong>
                  </div>
                  <div className="cm-stat">
                    <span>Recall</span>
                    <strong>{fmt(item.c.recall)}</strong>
                  </div>
                  <div className="cm-stat">
                    <span>F1</span>
                    <strong>{fmt(item.c.f1)}</strong>
                  </div>
                  <div className="cm-stat">
                    <span>MCC</span>
                    <strong>{fmt(item.c.mcc)}</strong>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="panel">
          <h2>Bên dưới phép xếp hạng của {modelA} ({ds.n} hàm test)</h2>
          <p className="panel-note">
            Toàn bộ {ds.n} hàm được sắp theo xác suất dự đoán <code>p</code> giảm dần từ trái
            sang phải (chia 80 nhóm). Màu càng đỏ đậm tức mật độ hàm lỗi thật càng cao.
          </p>
          <svg viewBox="0 0 640 120" width="100%">
            {rankedBins.bins.map((bin, idx) => {
              const x = (idx / rankedBins.bins.length) * 620 + 10;
              const bw = 620 / rankedBins.bins.length - 0.6;
              const alpha = 0.1 + 0.9 * bin.posRate;
              const barH = Math.max(8, bin.posRate * 78);
              return (
                <g key={idx}>
                  <rect
                    x={x}
                    y={86 - barH}
                    width={bw}
                    height={barH}
                    fill={`rgba(185, 28, 28, ${alpha.toFixed(2)})`}
                    rx={1}
                  />
                </g>
              );
            })}
            {/* Cut line at tauA */}
            {(() => {
              const cutX =
                (Math.min(rankedBins.cutBin, rankedBins.bins.length) /
                  rankedBins.bins.length) *
                  620 +
                10;
              return (
                <g>
                  <line
                    x1={cutX}
                    y1={4}
                    x2={cutX}
                    y2={94}
                    stroke="#0f3d6e"
                    strokeWidth={2.5}
                    strokeDasharray="4,3"
                  />
                  <text
                    x={Math.min(cutX + 4, 520)}
                    y={16}
                    fontSize="11"
                    fontWeight="700"
                    fill="#0f3d6e"
                  >
                    Cắt τ = {fmt(tauA, 2)}
                  </text>
                </g>
              );
            })()}
            <line x1={10} y1={86} x2={630} y2={86} stroke="#94a3b8" strokeWidth={1} />
            <text x={10} y={106} fontSize="11" fill="#475569">
              Điểm p cao nhất (bên trái = đoán lỗi)
            </text>
            <text x={455} y={106} fontSize="11" fill="#475569">
              Điểm p thấp nhất (đoán an toàn)
            </text>
          </svg>
          <div className="insight-box">
            <strong>Cách đọc trực quan:</strong>{' '}
            <strong>AP</strong> đánh giá xem vùng <em>cực trái</em> của thanh này có dồn đặc các
            cột đỏ cao hay không. <strong>AUROC</strong> đo mức độ các cột đỏ tập trung bên trái
            so với bên phải trên toàn dải. Còn <strong>MCC</strong> chỉ chấm đúng một nhát cắt tại
            đường kẻ dọc <code>τ = {fmt(tauA, 2)}</code>.
          </div>
        </div>
      </section>
        </>
      )}
    </div>
  );
}
