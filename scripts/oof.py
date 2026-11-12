import sys
import glob
import pandas as pd
import numpy as np

if len(sys.argv) < 2:
    print("Használat: python scripts/oof.py <modell_mappa>")
    sys.exit(1)

model_dir = sys.argv[1]

val_files = glob.glob(f"{model_dir}/*_val.csv")
assert len(val_files) == 4, f"Hiba: Pontosan 4 darab _val.csv fájlnak kellene lennie, de {len(val_files)} darab lett találva."

all_dfs = []

for f in sorted(val_files):
    df = pd.read_csv(f)
    
    df_fold = df[df['eval_ok'] == 1]
    
    fold_rmse = np.sqrt(np.mean((df_fold['pred'] - df_fold['usability']) ** 2))
    print(f"{f}: RMSE {fold_rmse:.4f} on {len(df_fold)}")
    
    all_dfs.append(df)

pooled_df = pd.concat(all_dfs, ignore_index=True)
pooled_df = pooled_df[pooled_df['eval_ok'] == 1]

pooled_rmse = np.sqrt(np.mean((pooled_df['pred'] - pooled_df['usability']) ** 2))

print(f"out-of-fold RMSE {pooled_rmse:.4f} on {len(pooled_df)} photographs")