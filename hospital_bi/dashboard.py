import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

df = pd.read_csv('hospital_patients_cleaned.csv')

total_patients = len(df)
total_revenue = df['Treatment_Cost'].sum()
total_revenue_cr = total_revenue / 1e7
avg_cost = df['Treatment_Cost'].mean()
avg_los = df['Length_of_Stay'].mean()
admitted_count = (df['Patient_Status'] == 'Admitted').sum()
discharged_count = (df['Patient_Status'] == 'Discharged').sum()
emergency_count = (df['Admission_Type'] == 'Emergency').sum()
emergency_pct = emergency_count / total_patients * 100

fig = plt.figure(figsize=(16, 10), facecolor='#F3F4F6')
gs = gridspec.GridSpec(4, 4, figure=fig, height_ratios=[0.65, 1.0, 1.85, 1.85],
                       hspace=0.45, wspace=0.30, left=0.05, right=0.96, top=0.95, bottom=0.06)

PRIMARY = '#0F4C81'
TEAL = '#0D9488'
CORAL = '#E11D48'
AMBER = '#D97706'
SLATE = '#475569'
CARD_BG = '#FFFFFF'
BORDER = '#E2E8F0'

# 1. Header Banner
ax_header = fig.add_subplot(gs[0, :])
ax_header.set_facecolor(PRIMARY)
ax_header.set_xticks([])
ax_header.set_yticks([])
for spine in ax_header.spines.values():
    spine.set_visible(False)
ax_header.text(0.02, 0.62, "Hospital Patient Analytics Dashboard", color='white',
               fontsize=22, fontweight='bold', va='center', transform=ax_header.transAxes)
ax_header.text(0.02, 0.25, "Power BI Layout Preview  |  Dataset: hospital_patients_cleaned.csv (10,000 Records, 2025–2026)",
               color='#CBD5E1', fontsize=11, va='center', transform=ax_header.transAxes)
ax_header.text(0.98, 0.45, "Filters:  Year  |  Department  |  City  |  Admission Type",
               color='#E2E8F0', fontsize=10, ha='right', va='center', transform=ax_header.transAxes,
               bbox=dict(boxstyle='round,pad=0.4', facecolor='#1E3A5F', edgecolor='#3B82F6', lw=1))

# 2. KPI Cards Row
kpis = [
    ("Total Patients", f"{total_patients:,}", f"{discharged_count:,} Discharged  |  {admitted_count:,} Admitted", PRIMARY),
    ("Total Treatment Revenue", f"₹{total_revenue_cr:.2f} Cr", f"Avg Cost: ₹{avg_cost:,.0f} / patient", TEAL),
    ("Avg Length of Stay", f"{avg_los:.1f} Days", "Across 7,929 discharged patients", AMBER),
    ("Emergency Admissions", f"{emergency_pct:.1f}%", f"{emergency_count:,} of {total_patients:,} cases", CORAL),
]

for i, (title, value, sub, accent) in enumerate(kpis):
    ax = fig.add_subplot(gs[1, i])
    ax.set_facecolor(CARD_BG)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    for spine in ax.spines.values():
        spine.set_color(BORDER)
        spine.set_linewidth(1)
    ax.plot([0, 1], [1, 1], color=accent, linewidth=7, transform=ax.transAxes, clip_on=False)
    ax.text(0.07, 0.74, title, fontsize=11, color=SLATE, fontweight='bold', va='center', transform=ax.transAxes)
    ax.text(0.07, 0.42, value, fontsize=22, color='#0F172A', fontweight='bold', va='center', transform=ax.transAxes)
    ax.text(0.07, 0.14, sub, fontsize=9, color='#64748B', va='center', transform=ax.transAxes)

# 3. Row 3: Monthly Admissions Trend & Revenue by Department
month_order = ['January', 'February', 'March', 'April', 'May', 'June',
               'July', 'August', 'September', 'October', 'November', 'December']
month_short_order = [m[:3] for m in month_order]
monthly_counts = df.groupby(['Admission_Year', 'Admission_Month']).size().unstack(level=0).reindex(month_order)

ax_trend = fig.add_subplot(gs[2, 0:2])
ax_trend.set_facecolor(CARD_BG)
for spine in ['top', 'right']:
    ax_trend.spines[spine].set_visible(False)
ax_trend.spines['left'].set_color(BORDER)
ax_trend.spines['bottom'].set_color(BORDER)

x = np.arange(len(month_short_order))
if 2025 in monthly_counts.columns:
    ax_trend.plot(x, monthly_counts[2025], marker='o', linewidth=2.5, color=PRIMARY, label='2025')
if 2026 in monthly_counts.columns:
    ax_trend.plot(x, monthly_counts[2026], marker='s', linewidth=2.5, color=TEAL, label='2026')
ax_trend.set_xticks(x)
ax_trend.set_xticklabels(month_short_order, fontsize=9, color=SLATE)
ax_trend.set_title("Monthly Admissions Trend (2025 vs 2026)", fontsize=12, fontweight='bold', color='#0F172A', pad=10, loc='left')
ax_trend.set_ylabel("Patients", fontsize=9, color=SLATE)
ax_trend.grid(axis='y', linestyle='--', alpha=0.5, color='#CBD5E1')
ax_trend.legend(frameon=False, loc='upper left', ncol=2)

dept_rev = df.groupby('Department')['Treatment_Cost'].sum().sort_values(ascending=True) / 1e7
ax_dept = fig.add_subplot(gs[2, 2:4])
ax_dept.set_facecolor(CARD_BG)
for spine in ['top', 'right']:
    ax_dept.spines[spine].set_visible(False)
ax_dept.spines['left'].set_color(BORDER)
ax_dept.spines['bottom'].set_color(BORDER)

bars = ax_dept.barh(dept_rev.index, dept_rev.values, color=PRIMARY, height=0.65)
ax_dept.set_title("Total Revenue by Department (₹ Crores)", fontsize=12, fontweight='bold', color='#0F172A', pad=10, loc='left')
ax_dept.set_xlabel("Revenue (₹ Cr)", fontsize=9, color=SLATE)
ax_dept.grid(axis='x', linestyle='--', alpha=0.5, color='#CBD5E1')
for bar in bars:
    w = bar.get_width()
    ax_dept.text(w + 0.06, bar.get_y() + bar.get_height()/2, f"₹{w:.2f} Cr",
                 va='center', fontsize=8.5, color='#1E293B', fontweight='bold')
ax_dept.set_xlim(0, dept_rev.max() * 1.18)

# 4. Row 4: Patient Status | Admission Type | City | Age Group
ax_status = fig.add_subplot(gs[3, 0])
ax_status.set_facecolor(CARD_BG)
status_counts = df['Patient_Status'].value_counts()
wedges, texts, autotexts = ax_status.pie(
    status_counts.values, labels=status_counts.index, autopct='%1.1f%%',
    startangle=90, colors=[TEAL, AMBER], wedgeprops=dict(width=0.45, edgecolor='white'),
    textprops=dict(fontsize=9, color='#1E293B'), pctdistance=0.77
)
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
ax_status.set_title("Patient Status", fontsize=12, fontweight='bold', color='#0F172A', pad=6)

ax_adm = fig.add_subplot(gs[3, 1])
ax_adm.set_facecolor(CARD_BG)
adm_counts = df['Admission_Type'].value_counts()
wedges2, texts2, autotexts2 = ax_adm.pie(
    adm_counts.values, labels=adm_counts.index, autopct='%1.1f%%',
    startangle=90, colors=[CORAL, PRIMARY], wedgeprops=dict(width=0.45, edgecolor='white'),
    textprops=dict(fontsize=9, color='#1E293B'), pctdistance=0.77
)
for autotext in autotexts2:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
ax_adm.set_title("Admission Type", fontsize=12, fontweight='bold', color='#0F172A', pad=6)

city_counts = df['City'].value_counts().sort_values(ascending=True)
ax_city = fig.add_subplot(gs[3, 2])
ax_city.set_facecolor(CARD_BG)
for spine in ['top', 'right']:
    ax_city.spines[spine].set_visible(False)
ax_city.spines['left'].set_color(BORDER)
ax_city.spines['bottom'].set_color(BORDER)
bars_c = ax_city.barh(city_counts.index, city_counts.values, color=TEAL, height=0.6)
ax_city.set_title("Patients by City", fontsize=12, fontweight='bold', color='#0F172A', pad=10, loc='left')
ax_city.grid(axis='x', linestyle='--', alpha=0.5, color='#CBD5E1')
for bar in bars_c:
    w = bar.get_width()
    ax_city.text(w + 18, bar.get_y() + bar.get_height()/2, f"{int(w):,}",
                 va='center', fontsize=8, color='#1E293B')
ax_city.set_xlim(0, city_counts.max() * 1.22)

age_counts = df['Age_Group'].value_counts().sort_values(ascending=False)
ax_age = fig.add_subplot(gs[3, 3])
ax_age.set_facecolor(CARD_BG)
for spine in ['top', 'right']:
    ax_age.spines[spine].set_visible(False)
ax_age.spines['left'].set_color(BORDER)
ax_age.spines['bottom'].set_color(BORDER)
bars_a = ax_age.bar(age_counts.index, age_counts.values, color=PRIMARY, width=0.6)
ax_age.set_title("Patients by Age Group", fontsize=12, fontweight='bold', color='#0F172A', pad=10, loc='left')
ax_age.tick_params(axis='x', rotation=25, labelsize=8.5)
ax_age.grid(axis='y', linestyle='--', alpha=0.5, color='#CBD5E1')
for bar in bars_a:
    h = bar.get_height()
    ax_age.text(bar.get_x() + bar.get_width()/2, h + 30, f"{int(h):,}",
                ha='center', fontsize=8, color='#1E293B')
ax_age.set_ylim(0, age_counts.max() * 1.18)

plt.savefig('hospital_powerbi_dashboard_preview.png', dpi=150, facecolor=fig.get_facecolor())
print("Updated preview saved.")