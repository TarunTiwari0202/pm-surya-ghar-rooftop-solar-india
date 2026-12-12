from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# 1. Set up paths relative to project root
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
CHARTS_DIR = BASE_DIR / "charts"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

# State/UT data from PIB Press Release (PRID=2204466), snapshot as on 09.12.2025
# Note: Blank cells in the PIB annexure are treated as 0 for numerical analysis.
rows = [
    (1, "Andhra Pradesh", 76617, 79210, 36381, 66070),
    (2, "Arunachal Pradesh", 1, 1, 0, 1),
    (3, "Assam", 63887, 64525, 4973, 51894),
    (4, "Bihar", 13649, 14096, 0, 12640),
    (5, "Chhattisgarh", 16498, 17847, 987, 10900),
    (6, "Goa", 1304, 1596, 798, 1110),
    (7, "Gujarat", 493161, 710102, 362675, 474051),
    (8, "Haryana", 44937, 50434, 1575, 41921),
    (9, "Himachal Pradesh", 5556, 5679, 502, 5018),
    (10, "Jharkhand", 1308, 1310, 357, 1146),
    (11, "Karnataka", 14471, 22833, 245, 13456),
    (12, "Kerala", 169227, 174097, 117697, 155907),
    (13, "Madhya Pradesh", 78062, 81361, 40594, 73299),
    (14, "Maharashtra", 363811, 580271, 105003, 328640),
    (15, "Manipur", 680, 680, 139, 629),
    (16, "Meghalaya", 32, 32, 2, 26),
    (17, "Mizoram", 727, 729, 156, 649),
    (18, "Nagaland", 129, 129, 0, 121),
    (19, "Odisha", 23774, 24125, 3949, 19763),
    (20, "Punjab", 10456, 10566, 0, 9488),
    (21, "Rajasthan", 108584, 111521, 8472, 98064),
    (22, "Sikkim", 23, 23, 0, 14),
    (23, "Tamil Nadu", 48652, 56258, 0, 44355),
    (24, "Telangana", 23675, 34110, 10234, 21215),
    (25, "Tripura", 1603, 1614, 178, 1344),
    (26, "Uttarakhand", 55229, 55391, 23367, 48214),
    (27, "Uttar Pradesh", 302140, 305397, 42707, 271181),
    (28, "West Bengal", 1107, 1170, 20, 330),
    (29, "Andaman and Nicobar Islands", 147, 166, 24, 128),
    (30, "Chandigarh", 957, 957, 148, 695),
    (31, "Jammu and Kashmir", 15985, 15985, 3958, 13616),
    (32, "Ladakh", 1077, 1077, 2744, 944),
    (33, "Lakshadweep", 685, 685, 1126, 651),
    (34, "NCT of Delhi", 5059, 8671, 1733, 4349),
    (35, "Puducherry", 2066, 2066, 785, 1849),
    (36, "DNH&DD", 482, 482, 51, 453),
]

columns = [
    "s_no",
    "state_ut",
    "rts_installations",
    "households_benefitted",
    "zero_energy_charge_consumers",
    "cfa_disbursed_installations",
]

df = pd.DataFrame(rows, columns=columns)

# Derived metrics
df["households_per_installation"] = (
    df["households_benefitted"] / df["rts_installations"]
).round(2)
df["cfa_disbursal_rate_pct"] = (
    df["cfa_disbursed_installations"] / df["rts_installations"] * 100
).round(1)
df["zero_bill_share_of_benefitted_pct"] = (
    df["zero_energy_charge_consumers"] / df["households_benefitted"] * 100
).round(1)

# Save clean CSV
csv_path = PROCESSED_DIR / "pmsg_mby_statewise_2025_12_09.csv"
df.to_csv(csv_path, index=False)

# Summary check against PIB reported totals (19,45,758 | 24,35,196 | 7,71,580 | 17,74,131)
print("Total RTS Installations:", df["rts_installations"].sum())
print("Total Households Benefitted:", df["households_benefitted"].sum())
print("Total Zero Energy Charge Consumers:", df["zero_energy_charge_consumers"].sum())
print("Total CFA Disbursed Installations:", df["cfa_disbursed_installations"].sum())

top10 = df.sort_values("households_benefitted", ascending=False).head(10)
print("\nTop 10 States/UTs by Households Benefitted:")
print(
    top10[
        [
            "state_ut",
            "rts_installations",
            "households_benefitted",
            "zero_energy_charge_consumers",
        ]
    ].to_string(index=False)
)

# Chart 1: Top 10 States/UTs by Households Benefitted
plt.figure(figsize=(10, 6))
top10_plot = top10.sort_values("households_benefitted", ascending=True)
bars = plt.barh(
    top10_plot["state_ut"],
    top10_plot["households_benefitted"] / 100000,
    color="#2E8B57",
)
plt.xlabel("Households Benefitted (in Lakhs)")
plt.title(
    "Top 10 States/UTs Under PM Surya Ghar (As on Dec 9, 2025)",
    fontsize=13,
    fontweight="bold",
)
plt.grid(axis="x", linestyle="--", alpha=0.4)
for bar in bars:
    w = bar.get_width()
    plt.text(
        w + 0.08,
        bar.get_y() + bar.get_height() / 2,
        f"{w:.2f}L",
        va="center",
        fontsize=9,
    )
plt.tight_layout()
plt.savefig(CHARTS_DIR / "top_states_households.png", dpi=300)
plt.close()

# Chart 2: Zero Energy Charge Consumers among Top 10 States
plt.figure(figsize=(10, 6))
plt.barh(
    top10_plot["state_ut"],
    top10_plot["zero_energy_charge_consumers"] / 1000,
    color="#1F6FEB",
)
plt.xlabel("Consumers with Zero Energy Charges (in Thousands)")
plt.title(
    "Zero-Bill Beneficiaries Among Top 10 States (As on Dec 9, 2025)",
    fontsize=13,
    fontweight="bold",
)
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "zero_bill_conversion.png", dpi=300)
plt.close()