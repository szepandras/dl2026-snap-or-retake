import sys, glob, pandas as pd, numpy as np

dfs = [pd.read_csv(f) for f in glob.glob(f"{sys.argv[1]}/*_val.csv")]
for f, df in zip(glob.glob(f"{sys.argv[1]}/*_val.csv"), dfs):
    d = df[df['eval_ok'] == 1]
    print(f"{f}: RMSE {np.sqrt(np.mean((d.pred - d.usability)**2)):.4f} on {len(d)}")

p = pd.concat(dfs).query('eval_ok == 1')
print(f"out-of-fold RMSE {np.sqrt(np.mean((p.pred - p.usability)**2)):.4f} on {len(p)} photographs")