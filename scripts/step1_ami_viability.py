import os, numpy as np, pandas as pd, matplotlib.pyplot as plt

os.makedirs("outputs_f3", exist_ok=True)

# 1. Core Parameters (PIDE 2025 & Meeks et al. 2025)
r, years, rate = 0.12, np.arange(1, 11), 39.46
ramp = np.array([0.50, 0.75] + [1.0] * 8)
pv_flat = np.sum(1 / (1 + r) ** years)
pv_ramp = np.sum(ramp / (1 + r) ** years)
pv_opex = (70 - 28) * 12 * pv_flat  # PKR 504/yr -> PKR 2,847.7 PV

def breakeven(capex, kwh, coll):
    return (capex - pv_opex) / (kwh * rate * coll * pv_ramp) * 100

def eval_3ph(capex, coll, rec=0.05, kwh=34107):
    cf = kwh * rec * rate * coll * ramp + 504
    dcf = cf / (1 + r) ** years
    cum = np.cumsum(dcf) - capex
    i = int(np.where(cum >= 0)[0][0])
    pb = i + (capex if i == 0 else -cum[i - 1]) / dcf[i]
    return round(cum[-1]), f"{pb:.1f} yrs"

# 2. Tables: OPEX Stress, Breakeven Hurdles, 3-Phase, & NEPRA FY24-25 DISCOs
opex = pd.DataFrame([
    ["IESCO AMI OPEX (Base)", 840, 336, 504, round(504 * pv_flat, 1)],
    ["LESCO Comms Only", 840, 840, 0, 0.0],
    ["LESCO Comms + 7% Defects", 840, 2380, -1540, round(-1540 * pv_flat, 1)],
], columns=["Scenario", "Manual/Yr", "AMI/Yr", "Net Saving/Yr", "10Yr PV (PKR)"])

rec_tiers = [("100% (Tier 1)", 1.0), ("91.5% (PESCO)", 0.915), ("74.2% (SEPCO/HESCO)", 0.742), ("38.7% (QESCO)", 0.387)]
be_1ph = pd.DataFrame([
    {"Recovery Tier": lbl, **{f"PKR {c/1000:.1f}k": round(breakeven(c, 3600, v), 2) for c in [21100, 30335, 55000]}}
    for lbl, v in rec_tiers
])

viab_3ph = pd.DataFrame([
    {"CAPEX": f"PKR {c//1000}k", "Recovery": lbl, "Breakeven %": round(breakeven(c, 34107, v), 2),
     "NPV @ 5%": eval_3ph(c, v)[0], "Payback @ 5%": eval_3ph(c, v)[1]}
    for c in [50000, 60000] for lbl, v in rec_tiers
])

discos = pd.DataFrame([
    ("MEPCO", 8.25, 13.81, 101.7), ("LESCO", 7.05, 13.70, 101.3), ("FESCO", 5.53, 9.02, 101.0),
    ("GEPCO", 4.95, 10.60, 101.5), ("PESCO", 4.02, 37.15, 91.5),  ("IESCO", 4.00, 8.61, 101.0),
    ("HESCO", 1.26, 27.89, 74.8),  ("SEPCO", 0.83, 39.18, 74.2),  ("QESCO", 0.73, 38.38, 38.7),
], columns=["DISCO", "Consumers (M)", "T&D Loss %", "Recovery %"])
discos["Blanket CAPEX (PKR B)"] = (discos["Consumers (M)"] * 30335.4 / 1000).round(1)

wtp = pd.DataFrame([
    ("Faisalabad", 49.5, 47.5), ("Islamabad", 29.6, 64.2), ("Rawalpindi", 22.8, 72.0),
    ("Multan", 17.9, 41.5),     ("Lahore", 12.1, 46.7),    ("Sukkur", 10.5, 93.0),
], columns=["City", "Bear 100% Cost %", "Prefer Installments %"])

# 3. Export Tables to Excel
with pd.ExcelWriter("outputs_f3/Finding3_Clean.xlsx") as w:
    for name, df in [("OPEX", opex), ("1Ph_Breakeven", be_1ph), ("3Ph_Viability", viab_3ph), ("DISCOs", discos), ("WTP", wtp)]:
        df.to_excel(w, sheet_name=name, index=False)

# 4. Three Simple Charts
pd.DataFrame({"Hardware": [67.6, 89.8], "Software/MDM": [18.1, 0.8], "Comms/Install/OPEX": [13.7, 9.4], "Insurance": [0.6, 0.0]},
             index=["IESCO ($120.8M)", "LESCO (PKR 16.2B)"]).plot(kind="bar", stacked=True, rot=0, title="AMI Cost Structure (%)")
plt.tight_layout(); plt.savefig("outputs_f3/01_costs.png", dpi=200); plt.close()

be_1ph.set_index("Recovery Tier").T.plot(kind="bar", rot=0, ylabel="Min. Annual Newly Billed Units (%)", title="Single-Phase Breakeven Hurdle")
plt.axhline(breakeven(50000, 34107, 1.0), color="k", ls="--", label="3-Phase (0.70%)"); plt.legend(fontsize=8)
plt.tight_layout(); plt.savefig("outputs_f3/02_breakeven.png", dpi=200); plt.close()

fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
discos.set_index("DISCO")["Blanket CAPEX (PKR B)"].plot(kind="barh", ax=a1, title="Blanket AMI CAPEX (PKR B)").invert_yaxis()
wtp.set_index("City").plot(kind="bar", ax=a2, rot=20, title="Consumer Cost-Sharing vs Installments (%)")
plt.tight_layout(); plt.savefig("outputs_f3/03_discos.png", dpi=200); plt.close()

print(be_1ph.to_string(index=False))