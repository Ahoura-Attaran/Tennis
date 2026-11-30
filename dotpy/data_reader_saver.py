import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns
import os 

data_path_start = r".\Tennis Schema\tennis_data\Raw"
save_dir = r".\Tennis Schema\tennis_data\Processed"

data = {}

for root, dirs, files in os.walk(data_path_start):
    for file in files:
        if file.endswith(".parquet"):
            table_name = file.rsplit("_", 1)[0]
            # tabels.add(table_name)
            if table_name not in data.keys():
                data[table_name] = []
                temp = pd.read_parquet(os.path.join(root, file))
                data[table_name].append(temp)
            else:
                temp = pd.read_parquet(os.path.join(root, file))
                data[table_name].append(temp)
                
all_dfs = {}
for key in data.keys():
    all_dfs[key] = pd.concat(data[key], ignore_index=True)
    
for tb, df in all_dfs.items():
    fpath = save_dir  + f"\{tb}.parquet"
    df.to_parquet(fpath, index=False)
    print(f"{tb} saved")