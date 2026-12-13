import { useMemo, useState } from 'react';
import rawPool from './data/b3_pool_data.json';
import rawPrompt from './data/b3_sample_prompt.json';

interface PairItem {
  pair_id: string;
  dataset: 'devign' | 'reveal';
  vulnerable_id: string;
  patched_id: string;
  evidence_level: string;
  method: string;
  test_uses: number;
  token_similarity: number | null;
  n_edits: number | null;
  main_kind: string;
  kinds: string[];
  key_difference: string;
  repo: string;
  patch_file: string;
  function: string;
  fix_commit: string;
  commit_subject: string;
  retrieval: {
    hybrid: number;
    jaccard: number;
    ast: number;
    semantic: number;
  } | null;
}

const POOL = rawPool as {
  stats: {
    devign: {
      raw_train_vuln: number;
      patched_rebuilt: number;
      exact_match: number;
      reviewed_accepted: number;
      budget_feasible: number;
      test_used: number;
    };
    reveal: {
      raw_train_vuln: number;
      retrieved_candidates: number;
      reviewed_accepted: number;
      budget_feasible: number;
      test_used: number;
    };
  };
  pairs: PairItem[];
};

const SAMPLE_PROMPT = rawPrompt as {
  id: string;
  pair_id: string;
  demo_ids: string[];
  prompt_sha256: string;
  prompt: string;
};

interface PromptSection {
  key: string;
  title: string;
  role: string;
  colorClass: string;
  content: string;
}

function splitPromptSections(prompt: string): PromptSection[] {
  const mNode = 'The node information of the code snippet is as follows:';
  const mVuln = 'The following example is Vulnerable.';
  const mNonVuln = 'The following example is Non-vulnerable.';
  const mKeyDiff = 'Key difference:';
  const mAnswer = 'Answer (0 or 1):';

  const iNode = prompt.indexOf(mNode);
  const iVuln = prompt.indexOf(mVuln);
  const iNonVuln = prompt.indexOf(mNonVuln);
  const iKeyDiff = prompt.indexOf(mKeyDiff);
  const iAnswer = prompt.indexOf(mAnswer);

  if (iNode < 0 || iVuln < 0 || iNonVuln < 0 || iKeyDiff < 0 || iAnswer < 0) {
    return [
      {
        key: 'full',
        title: 'Prompt đầy đủ',
        role: 'Toàn bộ văn bản prompt đầu vào cho Qwen3-Coder',
        colorClass: 'sec-blue',
        content: prompt,
      },
    ];
  }

  return [
    {
      key: 'target',
      title: '1. Chỉ dẫn nhiệm vụ & Mã nguồn hàm đích',
      role: 'Hàm test cần phân loại (devign:test:3 · ff_get_wav_header)',
      colorClass: 'sec-blue',
      content: prompt.slice(0, iNode).trim(),
    },
    {
      key: 'cpg',
      title: '2. Đồ thị thuộc tính mã (CPG) của hàm đích',
      role: 'Tối đa 40 nút và 80 cạnh trích xuất từ Joern',
      colorClass: 'sec-purple',
      content: prompt.slice(iNode, iVuln).trim(),
    },
    {
      key: 'vuln_demo',
      title: '3. Ví dụ đối lập — Vulnerable (nhãn 1)',
      role: 'Hàm trước khi vá trong cặp devign_19635_678 (devign:train:19635)',
      colorClass: 'sec-red',
      content: prompt.slice(iVuln, iNonVuln).trim(),
    },
    {
      key: 'nonvuln_demo',
      title: '4. Ví dụ đối lập — Non-vulnerable (nhãn 0)',
      role: 'Chính hàm đó sau khi vá trong cặp devign_19635_678 (devign:train:678)',
      colorClass: 'sec-green',
      content: prompt.slice(iNonVuln, iKeyDiff).trim(),
    },
    {
      key: 'key_diff',
      title: '5. Key difference (Điểm khác biệt mấu chốt)',
      role: 'Chú thích trực tiếp dòng vá lỗi và loại CWE tương ứng',
      colorClass: 'sec-amber',
      content: prompt.slice(iKeyDiff, iAnswer).trim(),
    },
    {
      key: 'answer',
      title: '6. Câu hỏi kết thúc & Đọc logit',
      role: 'Ép mô hình trả về một chữ số 0 hoặc 1 để tính p = σ(z₁ − z₀)',
      colorClass: 'sec-slate',
      content: prompt.slice(iAnswer).trim(),
    },
  ];
}

export default function B3PoolPage() {
  const [dsFilter, setDsFilter] = useState<'all' | 'devign' | 'reveal'>('all');
  const [useFilter, setUseFilter] = useState<'all' | 'used' | 'unused'>('all');
  const [kindFilter, setKindFilter] = useState<string>('all');
  const [search, setSearch] = useState<string>('');
  const [expandedPair, setExpandedPair] = useState<string | null>(null);
  const [expandedPromptSecs, setExpandedPromptSecs] = useState<Record<string, boolean>>({
    target: false,
    cpg: false,
    vuln_demo: false,
    nonvuln_demo: false,
    key_diff: true,
    answer: true,
  });

  const sections = useMemo(() => splitPromptSections(SAMPLE_PROMPT.prompt), []);

  const allKinds = useMemo(() => {
    const s = new Set<string>();
    POOL.pairs.forEach((p) => {
      if (p.main_kind) s.add(p.main_kind);
    });
    return Array.from(s).sort();
  }, []);

  const filteredPairs = useMemo(() => {
    const q = search.trim().toLowerCase();
    return POOL.pairs.filter((p) => {
      if (dsFilter !== 'all' && p.dataset !== dsFilter) return false;
      if (useFilter === 'used' && p.test_uses === 0) return false;
      if (useFilter === 'unused' && p.test_uses > 0) return false;
      if (kindFilter !== 'all' && p.main_kind !== kindFilter) return false;
      if (q) {
        const hay = `${p.pair_id} ${p.function} ${p.commit_subject} ${p.key_difference} ${p.main_kind} ${p.repo}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }, [dsFilter, useFilter, kindFilter, search]);

  const toggleAllPromptSecs = (open: boolean) => {
    const next: Record<string, boolean> = {};
    sections.forEach((s) => {
      next[s.key] = open;
    });
    setExpandedPromptSecs(next);
  };

  return (
    <div>
      {/* Section A: Pipeline */}
      <section className="panel" style={{ marginBottom: 16 }}>
        <h2>A. Quy trình tạo Pool các cặp demo đối lập cho nhánh B3</h2>
        <p className="panel-note">
          Cả hai tập dữ liệu đều chỉ lấy hàm từ <strong>tập train đã làm sạch</strong> (loại trùng
          SHA-256 với validation/test) rồi qua <strong>2 lượt duyệt tự động độc lập</strong> và{' '}
          <strong>lọc giới hạn ngân sách token</strong> trước khi ghép vào prompt.
        </p>

        <div className="pipeline-grid">
          {/* Devign */}
          <div className="pipeline-branch">
            <div className="pipeline-branch-header devign">
              <span>Nhánh Devign (Khôi phục từ commit vá FFmpeg / QEMU)</span>
              <span className="badge">Mức chứng cứ: patch_reconstructed</span>
            </div>
            <div className="pipeline-steps">
              <div className="p-step">
                <span className="p-num">9.933</span>
                <span className="p-label">Hàm có lỗ hổng trong train đã làm sạch</span>
              </div>
              <div className="p-arrow">→</div>
              <div className="p-step">
                <span className="p-num">7.061</span>
                <span className="p-label">Dựng lại được mã nguồn bản sau vá</span>
              </div>
              <div className="p-arrow">→</div>
              <div className="p-step">
                <span className="p-num">219</span>
                <span className="p-label">Khớp SHA-256 với hàm an toàn trong train</span>
              </div>
              <div className="p-arrow">→</div>
              <div className="p-step highlight-blue">
                <span className="p-num">91 (41,6%)</span>
                <span className="p-label">Qua duyệt 2 lượt &amp; loại trùng vế an toàn</span>
              </div>
              <div className="p-arrow">→</div>
              <div className="p-step highlight-green">
                <span className="p-num">84 cặp</span>
                <span className="p-label">Đạt ngân sách token (79 cặp dùng trên test)</span>
              </div>
            </div>
          </div>

          {/* ReVeal */}
          <div className="pipeline-branch">
            <div className="pipeline-branch-header reveal">
              <span>Nhánh ReVeal (Truy xuất tương đồng — không có metadata commit)</span>
              <span className="badge neutral">Mức chứng cứ: similarity_only</span>
            </div>
            <div className="pipeline-steps">
              <div className="p-step">
                <span className="p-num">1.522</span>
                <span className="p-label">Hàm có lỗ hổng trong train đã làm sạch</span>
              </div>
              <div className="p-arrow">→</div>
              <div className="p-step">
                <span className="p-num">1.522</span>
                <span className="p-label">Ghép hàm an toàn tương đồng nhất (GRACE)</span>
              </div>
              <div className="p-arrow">→</div>
              <div className="p-step highlight-blue">
                <span className="p-num">237 (15,6%)</span>
                <span className="p-label">Qua duyệt 2 lượt &amp; loại trùng vế an toàn</span>
              </div>
              <div className="p-arrow">→</div>
              <div className="p-step highlight-green">
                <span className="p-num">201 cặp</span>
                <span className="p-label">Đạt ngân sách token (145 cặp dùng trên test)</span>
              </div>
            </div>
          </div>
        </div>

        <div className="review-rules">
          <div className="rule-card">
            <strong>Lượt duyệt 1 (sim-reviewer-A):</strong> Kiểm tra cùng tên hàm, độ giống token ≥
            0,85, tối đa 6 vị trí sửa, và trích dẫn đúng dòng sửa trong <code>key_difference</code>.
          </div>
          <div className="rule-card">
            <strong>Lượt duyệt 2 (sim-reviewer-B):</strong> Kiểm tra sửa lỗi thuộc loại vá an ninh
            hợp lệ (không phải chỉ đổi định dạng/thẩm mỹ hay xóa kiểm tra bảo vệ).
          </div>
          <div className="rule-card">
            <strong>Lọc ngân sách &amp; ghép cặp cho hàm đích:</strong> Mỗi hàm ví dụ ≤ 1.500 token,{' '}
            <code>key_difference</code> ≤ 500 token; chọn cặp có Jaccard trung bình cao nhất với
            hàm đích mà không bị cắt cụt.
          </div>
        </div>
      </section>

      {/* Section B: Sample Prompt Anatomy */}
      <section className="panel" style={{ marginBottom: 16 }}>
        <div className="section-header-row">
          <div>
            <h2>B. Trực quan hóa Prompt thực tế của 1 mẫu ở B3</h2>
            <p className="panel-note" style={{ marginBottom: 0 }}>
              Mẫu hàm đích: <code>{SAMPLE_PROMPT.id}</code> · Ghép với cặp đối lập:{' '}
              <code>{SAMPLE_PROMPT.pair_id}</code> ({SAMPLE_PROMPT.demo_ids.join(' ↔ ')})
            </p>
          </div>
          <div style={{ display: 'flex', gap: 8 }}>
            <button className="btn" onClick={() => toggleAllPromptSecs(true)}>
              Mở rộng tất cả
            </button>
            <button className="btn" onClick={() => toggleAllPromptSecs(false)}>
              Thu gọn khối mã
            </button>
          </div>
        </div>

        <div className="prompt-anatomy" style={{ marginTop: 12 }}>
          {sections.map((sec) => {
            const isOpen = !!expandedPromptSecs[sec.key];
            const lines = sec.content.split('\n').length;
            return (
              <div key={sec.key} className={`prompt-sec ${sec.colorClass}`}>
                <div
                  className="prompt-sec-head"
                  onClick={() =>
                    setExpandedPromptSecs((prev) => ({ ...prev, [sec.key]: !prev[sec.key] }))
                  }
                >
                  <div>
                    <strong>{sec.title}</strong>
                    <span className="prompt-sec-role">{sec.role}</span>
                  </div>
                  <div className="prompt-sec-meta">
                    <span>{lines} dòng</span>
                    <span className="toggle-pill">{isOpen ? 'Thu gọn' : 'Xem nội dung'}</span>
                  </div>
                </div>
                {isOpen && <pre className="prompt-pre">{sec.content}</pre>}
              </div>
            );
          })}
        </div>
      </section>

      {/* Section C: Full List of Contrastive Pairs + Key Difference */}
      <section className="panel">
        <h2>
          C. Danh sách toàn bộ các cặp demo đối lập đã duyệt ({POOL.pairs.length} cặp: 91 Devign +
          237 ReVeal)
        </h2>
        <p className="panel-note">
          Hiển thị đầy đủ <code>key_difference</code> được tạo tự động cho từng cặp. Các cặp có số
          lượt dùng test &gt; 0 là các cặp đạt ngân sách token và thực tế được chọn cho ít nhất một
          hàm test.
        </p>

        <div className="pool-filters">
          <select
            value={dsFilter}
            onChange={(e) => setDsFilter(e.target.value as 'all' | 'devign' | 'reveal')}
          >
            <option value="all">Tất cả tập dữ liệu (328 cặp)</option>
            <option value="devign">Devign (91 cặp)</option>
            <option value="reveal">ReVeal (237 cặp)</option>
          </select>

          <select
            value={useFilter}
            onChange={(e) => setUseFilter(e.target.value as 'all' | 'used' | 'unused')}
          >
            <option value="all">Mọi trạng thái dùng trên test</option>
            <option value="used">Đã dùng trên tập test (224 cặp)</option>
            <option value="unused">Chưa dùng / vượt ngưỡng token (104 cặp)</option>
          </select>

          <select value={kindFilter} onChange={(e) => setKindFilter(e.target.value)}>
            <option value="all">Mọi loại thay đổi (main_kind)</option>
            {allKinds.map((k) => (
              <option key={k} value={k}>
                {k}
              </option>
            ))}
          </select>

          <input
            type="text"
            className="search-input"
            placeholder="Tìm theo pair_id, tên hàm, commit, CWE, code diff..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>

        <div className="pool-count">
          Đang hiển thị <strong>{filteredPairs.length}</strong> / {POOL.pairs.length} cặp
        </div>

        <div className="pool-table-wrap">
          <table className="pool-table">
            <thead>
              <tr>
                <th>Pair ID</th>
                <th>Tập</th>
                <th>Loại sửa chính</th>
                <th>Giống token</th>
                <th>Dùng test</th>
                <th>Key difference</th>
              </tr>
            </thead>
            <tbody>
              {filteredPairs.map((p) => {
                const isExp = expandedPair === p.pair_id;
                return (
                  <tr
                    key={p.pair_id}
                    className={isExp ? 'row-expanded' : ''}
                    onClick={() => setExpandedPair(isExp ? null : p.pair_id)}
                    style={{ cursor: 'pointer' }}
                  >
                    <td className="mono-cell">
                      <div>{p.pair_id}</div>
                      <div className="sub-id">
                        {p.vulnerable_id} ↔ {p.patched_id}
                      </div>
                    </td>
                    <td>
                      <span className={`ds-pill ${p.dataset}`}>{p.dataset}</span>
                    </td>
                    <td>
                      <span className="kind-pill">{p.main_kind || '—'}</span>
                      {p.n_edits !== null && (
                        <div className="sub-id">{p.n_edits} chỗ sửa</div>
                      )}
                    </td>
                    <td className="mono-cell">
                      {p.token_similarity !== null ? p.token_similarity.toFixed(4) : '—'}
                    </td>
                    <td className="mono-cell">
                      {p.test_uses > 0 ? (
                        <span className="used-pill">{p.test_uses} hàm</span>
                      ) : (
                        <span className="unused-pill">0</span>
                      )}
                    </td>
                    <td className="kd-cell">
                      <div className={isExp ? '' : 'kd-clamp'}>{p.key_difference}</div>
                      {isExp && (
                        <div className="pair-extra">
                          {p.dataset === 'devign' ? (
                            <div>
                              <strong>Nguồn commit:</strong> {p.repo} · <code>{p.patch_file}</code>{' '}
                              · hàm <code>{p.function}</code> · commit{' '}
                              <code>{p.fix_commit.slice(0, 10)}</code>
                            </div>
                          ) : (
                            p.retrieval && (
                              <div>
                                <strong>Điểm truy xuất tương đồng:</strong> hybrid{' '}
                                {p.retrieval.hybrid.toFixed(4)} · jaccard{' '}
                                {p.retrieval.jaccard.toFixed(4)} · ast {p.retrieval.ast.toFixed(4)} ·
                                semantic {p.retrieval.semantic.toFixed(4)}
                              </div>
                            )
                          )}
                        </div>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
