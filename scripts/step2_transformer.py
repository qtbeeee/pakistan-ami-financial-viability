import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

OUT_DIR = "outputs_finding4"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams.update({
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
})
NAVY, BLUE, GREEN, ORANGE, RED, GRAY = "#1f4e78", "#2e75b6", "#2e7d32", "#ed7d31", "#c62828", "#757575"

# 1. Verified NEPRA PER FY 2024-25 Data (9 Reporting XW-DISCOs)
nepra = pd.DataFrame([
    ("PESCO", 4021225, 37.15, 87.48,  91.50), ("QESCO",  733712, 38.38, 52.41,  38.70),
    ("SEPCO",  828053, 39.18, 36.04,  74.20), ("HESCO", 1261129, 27.89, 27.14,  74.80),
    ("LESCO", 7054612, 13.70, 35.17, 101.30), ("MEPCO", 8250448, 13.81, 14.01, 101.70),
    ("GEPCO", 4945225, 10.60,  5.50, 101.50), ("IESCO", 3997826,  8.61,  4.78, 101.00),
    ("FESCO", 5531719,  9.02,  2.97, 101.00),
], columns=["DISCO", "Consumers", "TD_Loss_%", "TD_Loss_PKR_B", "Recovery_%"])

tot_cons = nepra["Consumers"].sum()
tot_td_loss = nepra["TD_Loss_PKR_B"].sum()
blanket_total_b = (tot_cons * 30335.4) / 1e9  # PKR 1,111.0B (LESCO rate)

nepra["Est_DTs"] = np.round(nepra["Consumers"] / 82).astype(int)
nepra["TD_Loss_Per_DT_k"] = (nepra["TD_Loss_PKR_B"] * 1e6) / nepra["Est_DTs"]

# --- CHART 1: CAPEX Targeting Comparison ---
n_dts = tot_cons / 82
basic_dt_b = (n_dts * 100_000) / 1e9
full_dt_b = (n_dts * 500_000) / 1e9
vals = [blanket_total_b, full_dt_b + 0.20 * blanket_total_b, basic_dt_b + 0.20 * blanket_total_b, basic_dt_b]
labels = [
    "1. Blanket Consumer\nAMI (100% Users)",
    "2. Hybrid: Full DT\n(PKR 500k) + Top 20%",
    "3. Hybrid: Basic DT\n(PKR 100k) + Top 20%",
    "4. Basic DT Layer\nOnly (100% DTs)",
]

fig, ax = plt.subplots(figsize=(9.2, 4.8))
bars = ax.bar(labels, vals, color=[RED, ORANGE, BLUE, GREEN], width=0.50)
ax.set_ylabel("Estimated National CAPEX (PKR Billions)")
ax.set_title("Finding 4: Transformer-Level Targeting Cuts Upfront CAPEX by 60%–76%\n(9 Reporting XW-DISCOs = 36.62M Consumers; Baseline = 82 Consumers/DT)", pad=10)
ax.set_ylim(0, 1300)
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.set_axisbelow(True)
for bar, v in zip(bars, vals):
    ax.text(bar.get_x() + bar.get_width()/2, v + 25, f"PKR {v:,.1f}B\n({v/blanket_total_b*100:.1f}% of Blanket)",
            ha="center", va="bottom", fontsize=8.5, fontweight="bold")
fig.text(0.5, -0.02, "Sources: NEPRA PER FY 2024-25 (36.62M consumers); PIDE RR-216 (PKR 30,335/consumer; PKR 45k LT-CT hardware); Meeks et al. (2023) (~82 homes/DT).",
         ha="center", fontsize=8.0, color=GRAY)
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, "01_dt_capex_targeting.png"), dpi=300, bbox_inches="tight")
plt.close()

# --- CHART 2: Loss Concentration & Loss Exposed per Transformer ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 4.9))
high4 = nepra[nepra["DISCO"].isin(["PESCO", "QESCO", "SEPCO", "HESCO"])]
cats = ["Share of\nConsumers", "Share of T&D\nBreach Loss (PKR)", "Share of Gross\nRecovery Shortfall"]
high4_pct = [high4["Consumers"].sum() / tot_cons * 100, high4["TD_Loss_PKR_B"].sum() / tot_td_loss * 100, 100.0]
other5_pct = [100 - x for x in high4_pct]

ax1.bar(cats, high4_pct, label="4 High-Loss DISCOs (PESCO, QESCO, SEPCO, HESCO)", color=RED, width=0.46)
ax1.bar(cats, other5_pct, bottom=high4_pct, label="5 Tier-1 DISCOs (IESCO, FESCO, GEPCO, LESCO, MEPCO)", color=NAVY, width=0.46)
for i, (h, o) in enumerate(zip(high4_pct, other5_pct)):
    ax1.text(i, h / 2, f"{h:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)
    if o > 8:
        ax1.text(i, h + o / 2, f"{o:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)
ax1.set_ylabel("Share of 9 XW-DISCOs Total (%)")
ax1.set_title("A. Extreme Loss Concentration (NEPRA FY 2024-25)\n18.7% of Consumers Drive 76.5% of T&D Breach Losses")
ax1.set_ylim(0, 114)
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=1, frameon=True, fontsize=8.3)

nepra_sorted = nepra.sort_values("TD_Loss_Per_DT_k", ascending=False)
b_cols = [RED if d in ("PESCO", "QESCO", "SEPCO", "HESCO") else NAVY for d in nepra_sorted["DISCO"]]
bars_b = ax2.barh(nepra_sorted["DISCO"], nepra_sorted["TD_Loss_Per_DT_k"], color=b_cols)
ax2.invert_yaxis()
ax2.axvline(100, color=GREEN, linestyle="--", linewidth=1.3, label="Basic DT Meter CAPEX (PKR 100k)")
ax2.set_xlabel("Annual T&D Breach Loss per Transformer (PKR Thousands/Yr)")
ax2.set_title("B. Annual Financial Loss Exposed per Transformer\n(82 Consumers/DT; Compares vs PKR 100k Basic DT Meter)")
ax2.set_xlim(0, 7100)
ax2.grid(axis="x", linestyle="--", alpha=0.35)
ax2.set_axisbelow(True)
for bar in bars_b:
    w = bar.get_width()
    ax2.text(w + 70, bar.get_y() + bar.get_height()/2, f"PKR {w:,.0f}k/yr", va="center", fontsize=8.2, fontweight="bold")
ax2.legend(loc="lower right", frameon=True, fontsize=8.3)
fig.text(0.5, -0.05, "Source: Author calculations from NEPRA PER FY 2024-25 (Tables 02, 04, 11; PKR 265.01B T&D breach loss; PKR 169B gross recovery shortfall in 4 DISCOs).",
         ha="center", fontsize=8.0, color=GRAY)
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, "02_loss_concentration_by_dt.png"), dpi=300, bbox_inches="tight")
plt.close()

# --- CHART 3: Institutional & Organizational Proof ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 4.9))
labels_a = ["MEPCO Satisfaction\n(83% Consent)", "LESCO Satisfaction\n(0% Consent)",
            "Kyrgyz Voltage\nFluctuation Cut", "Kyrgyz Theft Cut\n(Unenforced Alarms)"]
vals_a = [85.9, 27.3, 98.2, 0.0]
bars_a = ax1.bar(labels_a, vals_a, color=[GREEN, RED, BLUE, GRAY], width=0.50)
ax1.set_ylabel("Observed Outcome / Reduction (%)")
ax1.set_title("A. Hardware Fails Without Consent & Enforcement\n(PIDE 2025; Meeks et al. 2023)")
ax1.set_ylim(0, 114)
ax1.tick_params(axis="x", labelsize=8.4)
ax1.grid(axis="y", linestyle="--", alpha=0.35)
ax1.set_axisbelow(True)
for bar, v in zip(bars_a, vals_a):
    ax1.text(bar.get_x() + bar.get_width()/2, v + 2.2, f"{v:.1f}%" if v > 0 else "0.0% (No Action)",
             ha="center", fontweight="bold", fontsize=8.5)

labels_b = ["Meter Reader\nEmployment", "Quant / Data Staff\nEmployment",
            "Loss Rate (3+ Yrs,\nHigh-Loss Utilities)", "Outage Duration\n(SAIDI, Texas)", "Outage Frequency\n(SAIFI, Texas)"]
vals_b = [-18.6, +7.4, -6.7, -7.8, 0.0]
bars_b = ax2.barh(labels_b, vals_b, color=[ORANGE, GREEN, BLUE, BLUE, GRAY], height=0.54)
ax2.axvline(0, color="black", linewidth=1.0)
ax2.invert_yaxis()
ax2.set_xlabel("Associated % Change After AMI Adoption")
ax2.set_title("B. Complementary Organizational Capital & Grid Limits\n(Meeks, Pless, & Wang 2025, U.S. Utilities)")
ax2.set_xlim(-25, 14)
ax2.grid(axis="x", linestyle="--", alpha=0.35)
ax2.set_axisbelow(True)
for bar, v in zip(bars_b, vals_b):
    ax2.text(v + (0.8 if v >= 0 else -0.8), bar.get_y() + bar.get_height()/2,
             f"{v:+.1f}%" if v != 0 else "0.0% (n.s.)", va="center", ha="left" if v >= 0 else "right",
             fontsize=8.5, fontweight="bold")
fig.text(0.5, -0.02, "Sources: Malik et al. (2025) Table 16 & Fig. 23; Meeks et al. (2023) Table 2 & Sec. 6.1; Meeks, Pless, & Wang (2025) Tables 2, 4, & 5.",
         ha="center", fontsize=8.0, color=GRAY)
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, "03_institutional_proof.png"), dpi=300, bbox_inches="tight")
plt.close()

print("Saved all 3 polished Finding 4 charts in ./outputs_finding4/")