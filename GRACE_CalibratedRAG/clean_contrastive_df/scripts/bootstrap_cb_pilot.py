#!/usr/bin/env python3
"""Paired group-bootstrap (5,000 draws, seed 20261117) of CB-df-gated vs P0-df, B2, B0 on the
500+500 Pilot split, plus AUROC on the gated / non-gated subsets. Usage: python bootstrap_cb_pilot.py <repo_root>"""
import json, sys
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score, average_precision_score
R=sys.argv[1]
G=R+'/GRACE'; C=R+'/GRACE_CalibratedRAG'
man=json.load(open(C+'/pilot/output/pilot_manifest.json'))
lab=pd.read_parquet(G+'/output/frozen_inputs/inputs.parquet'); lab['id']=lab['id'].astype(str)
def load(p): return {str(r['id']):float(r['s']) for r in map(json.loads,open(p,encoding='utf-8'))}
out={}
for ds in ('devign','reveal'):
    ids=man['datasets'][ds]['ids']
    sub=lab[(lab.dataset==ds)&(lab.split=='validation')].set_index('id').loc[ids]
    y=sub.target_label.to_numpy(); g=sub.group_id.astype(str).to_numpy()
    arms={'CB-df-gated':C+f'/clean_contrastive_df/results/CB-df-gated/output/seed_42/{ds}/pilot/records.jsonl',
          'CB-df-diff':C+f'/clean_contrastive_df/results/CB-df-diff/output/seed_42/{ds}/pilot/records.jsonl',
          'P0-df':C+f'/pilot/results/P0-df/output/seed_42/{ds}/pilot/records.jsonl',
          'B2':G+f'/history/{ds}/validation/B2/42/records.jsonl',
          'B0':G+f'/history/{ds}/validation/B0/42/records.jsonl'}
    S={}
    for a,p in arms.items():
        try: d=load(p); S[a]=np.array([d[i] for i in ids])
        except Exception as e: print('miss',a,e)
    pr=[json.loads(l) for l in open(C+f'/clean_contrastive_df/prompts/CB-df-gated/{ds}/pilot/prompts.jsonl',encoding='utf-8')]
    gate=np.array(['minimal security patch' in r['prompt'] for r in pr]); assert [r['id'] for r in pr]==ids
    ug=np.unique(g); idx={k:np.where(g==k)[0] for k in ug}
    rng=np.random.default_rng(20261117)
    res={'n_gate':int(gate.sum()),'pos_gate':int(y[gate].sum()),'pos_nogate':int(y[~gate].sum())}
    for a in S:
        res[a]={'auroc':roc_auc_score(y,S[a]),'ap':average_precision_score(y,S[a]),
                'auroc_gate':roc_auc_score(y[gate],S[a][gate]),'auroc_nogate':roc_auc_score(y[~gate],S[a][~gate]),
                'eq_P0_nogate':bool(np.allclose(S[a][~gate],S['P0-df'][~gate])) if 'P0-df' in S else None}
    D={b:{'auroc':[],'ap':[]} for b in ('P0-df','B2','B0')}
    for _ in range(5000):
        ch=rng.choice(ug,len(ug)); ii=np.concatenate([idx[k] for k in ch])
        if y[ii].min()==y[ii].max(): continue
        a=S['CB-df-gated'][ii]
        for b in D:
            D[b]['auroc'].append(roc_auc_score(y[ii],a)-roc_auc_score(y[ii],S[b][ii]))
            D[b]['ap'].append(average_precision_score(y[ii],a)-average_precision_score(y[ii],S[b][ii]))
    res['delta']={b:{m:[float(np.mean(v)),float(np.percentile(v,2.5)),float(np.percentile(v,97.5))] for m,v in D[b].items()} for b in D}
    out[ds]=res
txt=json.dumps(out,indent=1,default=float)
open(C+"/clean_contrastive_df/output/cb_pilot_bootstrap.json","w",encoding="utf-8").write(txt+"\n")
print(txt)
