import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = sys.argv[1]  # thư mục images
plt.rcParams.update({'font.family': 'Arial', 'font.size': 9, 'axes.edgecolor': '#9c9c9c',
                     'axes.labelcolor': '#2d3142', 'xtick.color': '#2d3142', 'ytick.color': '#2d3142',
                     'pdf.fonttype': 42})
C = {'Devign': '#257de0', 'ReVeal': '#f47230'}
M = {'Devign': 'o', 'ReVeal': 's'}


def fmt(v):
    return f'{v:.2f}'.replace('.', ',')


# ---------- Pilot ----------
cfg = ['B0', 'B2 (GRACE)', 'B2-nocpg', 'P1-rule', 'P2-rule-diff', 'P0-df', 'CB-df', 'CB-df-diff', 'CB-df-gated']
auroc = {'Devign': [0.5072, 0.5094, 0.5477, 0.4860, 0.4806, 0.5813, 0.5319, 0.5174, 0.5817],
         'ReVeal': [0.6046, 0.5613, 0.5905, 0.6243, 0.6295, 0.6743, 0.5554, 0.5867, 0.7141]}
ap = {'Devign': [0.4622, 0.4565, 0.4699, 0.4289, 0.4221, 0.4990, 0.4590, 0.4526, 0.5018],
      'ReVeal': [0.1629, 0.1340, 0.1637, 0.1612, 0.1658, 0.1819, 0.2030, 0.2369, 0.3260]}
y = list(range(len(cfg)))[::-1]
fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.6), sharey=True,
                         gridspec_kw={'width_ratios': [1.3, 1, 1], 'wspace': 0.12})
panels = [('AUROC', auroc, ['Devign', 'ReVeal'], 0.5),
          ('AP, Devign', ap, ['Devign'], 217 / 500), ('AP, ReVeal', ap, ['ReVeal'], 47 / 500)]
for ax, (title, data, dss, ref) in zip(axes, panels):
    ax.axvline(ref, color='#9c9c9c', lw=1, ls='--', zorder=0)
    for yy in y:
        ax.axhline(yy, color='#ececec', lw=0.8, zorder=0)
    for ds in dss:
        off = 0.14 if len(dss) == 2 and ds == 'Devign' else (-0.14 if len(dss) == 2 else 0)
        ax.scatter(data[ds], [v + off for v in y], s=34, color=C[ds], marker=M[ds],
                   edgecolor='white', linewidth=1, zorder=3, label=ds)
    ax.set_title(title, fontsize=10, color='#2d3142', loc='left')
    for s in ('top', 'right', 'left'):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis='y', length=0)
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: fmt(v)))
    ax.tick_params(axis='x', labelsize=8)
axes[0].set_yticks(y)
axes[0].set_yticklabels(cfg)
for lab in axes[0].get_yticklabels():
    if lab.get_text() == 'CB-df-gated':
        lab.set_fontweight('bold')
# annotate the gated values
axes[0].annotate(fmt(0.7141), (0.7141, y[-1] - 0.14), xytext=(6, -3), textcoords='offset points', fontsize=8, color='#2d3142')
axes[2].annotate(fmt(0.3260), (0.3260, y[-1]), xytext=(-8, 6), textcoords='offset points', fontsize=8, color='#2d3142', ha='right')
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.02))
fig.text(0.99, 0.005, 'Nét đứt: mức ngẫu nhiên (AUROC 0,5, AP bằng tỷ lệ hàm có lỗ hổng)', ha='right', fontsize=7.5, color='#6b7080')
fig.subplots_adjust(left=0.12, right=0.99, top=0.9, bottom=0.17)
fig.savefig(OUT + '/ch5_pilot_auroc.pdf')

# ---------- Test forest ----------
comp = ['CB-df-gated − P0-df', 'CB-df-gated − B2', 'CB-df-gated − B2-nocpg', 'CB-df-gated − B0',
        'P0-df − B2', 'P0-df − B2-nocpg', 'P0-df − B1', 'P0-df − B0', 'P0-df − P0-df-flip']
d = {'Devign': [(-0.0011, -0.0173, 0.0146), (0.0399, 0.0104, 0.0707), (0.0372, 0.0090, 0.0656),
                (0.0299, 0.0042, 0.0555),
                (0.0409, 0.0079, 0.0778), (0.0383, 0.0066, 0.0722), (0.0379, 0.0107, 0.0680),
                (0.0309, 0.0027, 0.0614), (0.0955, 0.0564, 0.1355)],
     'ReVeal': [(0.0260, 0.0052, 0.0482), (0.0950, 0.0576, 0.1340), (0.0951, 0.0557, 0.1329),
                (0.0871, 0.0425, 0.1295),
                (0.0689, 0.0269, 0.1119), (0.0691, 0.0271, 0.1091), (0.0510, 0.0095, 0.0915),
                (0.0611, 0.0151, 0.1065), (0.0532, -0.0029, 0.1106)]}
y = list(range(len(comp)))[::-1]
fig, ax = plt.subplots(figsize=(7.6, 4.6))
ax.axhline(4.5, color='#d4d4d4', lw=0.8, zorder=0)
ax.axvline(0, color='#6b7080', lw=1)
ax.axvline(0.02, color='#9c9c9c', lw=1, ls='--')
for ds, off in (('Devign', 0.14), ('ReVeal', -0.14)):
    for yy, (m, lo, hi) in zip(y, d[ds]):
        ax.plot([lo, hi], [yy + off] * 2, color=C[ds], lw=2, solid_capstyle='round', zorder=2)
        ax.scatter([m], [yy + off], s=34, color=C[ds], marker=M[ds], edgecolor='white', linewidth=1, zorder=3,
                   label=ds if yy == y[0] else None)
ax.set_yticks(y)
ax.set_yticklabels(comp)
for lab in ax.get_yticklabels():
    if lab.get_text().startswith('CB-df-gated'):
        lab.set_fontweight('bold')
ax.set_xlabel('ΔAUROC trên split test, CI 95%')
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f'{v:+.2f}'.replace('.', ',') if v else '0'))
for s in ('top', 'right', 'left'):
    ax.spines[s].set_visible(False)
ax.tick_params(axis='y', length=0)
ax.text(0.021, y[0] + 0.45, 'δ = 0,02', fontsize=7.5, color='#6b7080')
ax.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False)
fig.tight_layout()
fig.savefig(OUT + '/ch5_test_ci.pdf')
print('ok')
