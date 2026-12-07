import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs/static", exist_ok=True)

df = pd.read_csv('data/simulated_scada.csv')
f = df[df['turbine_id']==0].dropna(subset=['gearbox_oil_temp','ambient_temp','power']).copy()
f['group'] = ['High Power' if x > f['power'].median() else 'Low Power' for x in f['power']]

# Fig 1 - Histogram
plt.figure()
plt.hist(f['gearbox_oil_temp'], bins=30)
plt.xlabel("Gearbox Oil Temp (°C)")
plt.ylabel("Count")
plt.title("Fig. 1 - Distribution of Gearbox Oil Temp (Turbine 0, N=5000)")
plt.tight_layout()
plt.savefig("outputs/static/fig1_distribution.png", dpi=300)
plt.close()

# Fig 2 - Scatter
plt.figure()
plt.scatter(f['power'], f['gearbox_oil_temp'], s=5, alpha=0.4)
plt.xlabel("Power (kW)")
plt.ylabel("Gearbox Oil Temp (°C)")
plt.title("Fig. 2 - Power vs Gearbox Oil Temp (r=0.543)")
plt.tight_layout()
plt.savefig("outputs/static/fig2_scatter.png", dpi=300)
plt.close()

# Fig 3 - Boxplot
plt.figure()
plt.boxplot([f[f['group']=='Low Power']['gearbox_oil_temp'],
             f[f['group']=='High Power']['gearbox_oil_temp']],
            tick_labels=['Low Power','High Power'])
plt.ylabel("Gearbox Oil Temp (°C)")
plt.title("Fig. 3 - Low vs High Power (18.13 vs 26.18 °C)")
plt.tight_layout()
plt.savefig("outputs/static/fig3_boxplot.png", dpi=300)
plt.close()