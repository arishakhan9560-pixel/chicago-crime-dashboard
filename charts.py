import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

# ── Color Palette ──────────────────────────────────────────────────────────────
PALETTE = [
    "#E63946", "#457B9D", "#F4A261", "#2A9D8F",
    "#E9C46A", "#264653", "#A8DADC", "#F77F00",
    "#6A4C93", "#1982C4"
]
BG_COLOR   = "#0F1117"
CARD_COLOR = "#1A1D27"
TEXT_COLOR = "#E0E0E0"
ACCENT     = "#E63946"

def _style(fig, ax_list=None):
    fig.patch.set_facecolor(BG_COLOR)
    if ax_list is None:
        ax_list = fig.get_axes()
    for ax in ax_list:
        ax.set_facecolor(CARD_COLOR)
        ax.tick_params(colors=TEXT_COLOR, labelsize=9)
        ax.xaxis.label.set_color(TEXT_COLOR)
        ax.yaxis.label.set_color(TEXT_COLOR)
        ax.title.set_color(TEXT_COLOR)
        for spine in ax.spines.values():
            spine.set_color("#333344")
    return fig


# 1. PIE CHART – crime type distribution
def pie_chart(df):
    counts = df['Primary Type'].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(7, 5))
    wedges, texts, autotexts = ax.pie(
        counts, labels=counts.index, autopct='%1.1f%%',
        colors=PALETTE, startangle=140,
        textprops={'color': TEXT_COLOR, 'fontsize': 8}
    )
    for at in autotexts:
        at.set_color(BG_COLOR)
        at.set_fontsize(7)
    ax.set_title("Top 10 Crime Type Distribution", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    return _style(fig)


# 2. HISTOGRAM – crimes by hour of day
def histogram(df):
    fig, ax = plt.subplots(figsize=(8, 4))
    hours = df['Hour'].dropna()
    ax.hist(hours, bins=24, range=(0, 24), color=ACCENT, edgecolor=BG_COLOR, alpha=0.9)
    ax.set_title("Crime Frequency by Hour of Day", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    ax.set_xlabel("Hour (0–23)", color=TEXT_COLOR)
    ax.set_ylabel("Number of Crimes", color=TEXT_COLOR)
    ax.xaxis.set_major_locator(mticker.MultipleLocator(2))
    return _style(fig)


# 3. LINE CHART – crimes per year
def line_chart(df):
    yearly = df.groupby('Year').size().reset_index(name='Count')
    yearly = yearly[yearly['Year'] >= 2001]
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(yearly['Year'], yearly['Count'], color=ACCENT, linewidth=2.5, marker='o', markersize=5)
    ax.fill_between(yearly['Year'], yearly['Count'], alpha=0.15, color=ACCENT)
    ax.set_title("Total Crimes Per Year (Trend)", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    ax.set_xlabel("Year", color=TEXT_COLOR)
    ax.set_ylabel("Number of Crimes", color=TEXT_COLOR)
    return _style(fig)


# 4. BAR CHART – top 10 crime types
def bar_chart(df):
    counts = df['Primary Type'].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(counts.index[::-1], counts.values[::-1], color=PALETTE)
    ax.set_title("Top 10 Crime Types by Frequency", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    ax.set_xlabel("Count", color=TEXT_COLOR)
    for bar, val in zip(bars, counts.values[::-1]):
        ax.text(bar.get_width() + counts.max()*0.01, bar.get_y() + bar.get_height()/2,
                f'{val:,}', va='center', color=TEXT_COLOR, fontsize=8)
    return _style(fig)


# 5. SCATTER PLOT – Beat vs District (sample)
def scatter_plot(df):
    sample = df[['Beat', 'District_num']].dropna().sample(min(5000, len(df)), random_state=1)
    sample['Beat'] = pd.to_numeric(sample['Beat'], errors='coerce')
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(sample['Beat'], sample['District_num'], alpha=0.3, s=10, color=PALETTE[1])
    ax.set_title("Beat vs District (Sample)", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    ax.set_xlabel("Beat", color=TEXT_COLOR)
    ax.set_ylabel("District", color=TEXT_COLOR)
    return _style(fig)


# 6. BOX PLOT – crimes per month spread across years
def box_plot(df):
    monthly = df.groupby(['Year', 'Month']).size().reset_index(name='Count')
    monthly = monthly[monthly['Year'] >= 2001]
    fig, ax = plt.subplots(figsize=(10, 5))
    months = sorted(monthly['Month'].unique())
    data_per_month = [monthly[monthly['Month'] == m]['Count'].values for m in months]
    bp = ax.boxplot(data_per_month, patch_artist=True, notch=False,
                    medianprops=dict(color=ACCENT, linewidth=2))
    for patch, color in zip(bp['boxes'], PALETTE * 3):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax.set_xticklabels(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
    ax.set_title("Monthly Crime Count Distribution (Box Plot)", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    ax.set_xlabel("Month", color=TEXT_COLOR)
    ax.set_ylabel("Crimes per Year", color=TEXT_COLOR)
    return _style(fig)


# 7. HEATMAP – correlation matrix of numeric features
def heatmap(df):
    num_cols = ['Year', 'Month', 'Hour', 'Beat', 'District_num', 'Ward', 'Community Area']
    available = [c for c in num_cols if c in df.columns]
    corr_df = df[available].apply(pd.to_numeric, errors='coerce').corr()
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.heatmap(corr_df, annot=True, fmt='.2f', cmap='RdYlBu_r',
                ax=ax, linewidths=0.5, annot_kws={'size': 8},
                cbar_kws={'shrink': 0.8})
    ax.set_title("Feature Correlation Heatmap", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    ax.tick_params(colors=TEXT_COLOR)
    return _style(fig)


# 8. AREA CHART – arrest vs non-arrest over years
def area_chart(df):
    grp = df.groupby(['Year', 'Arrest']).size().unstack(fill_value=0).reset_index()
    grp = grp[grp['Year'] >= 2001]
    fig, ax = plt.subplots(figsize=(9, 4))
    if True in grp.columns:
        ax.fill_between(grp['Year'], grp[True], alpha=0.7, color=PALETTE[2], label='Arrested')
    if False in grp.columns:
        ax.fill_between(grp['Year'], grp[False], alpha=0.4, color=PALETTE[0], label='Not Arrested')
    ax.set_title("Arrests vs Non-Arrests Over Years (Area)", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    ax.set_xlabel("Year", color=TEXT_COLOR)
    ax.set_ylabel("Number of Cases", color=TEXT_COLOR)
    ax.legend(facecolor=CARD_COLOR, labelcolor=TEXT_COLOR)
    return _style(fig)


# 9. COUNT PLOT – top location descriptions
def count_plot(df):
    top_locs = df['Location Description'].value_counts().head(12)
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = (PALETTE * 3)[:len(top_locs)]
    ax.barh(top_locs.index[::-1], top_locs.values[::-1], color=colors)
    ax.set_title("Top 12 Crime Location Types (Count Plot)", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    ax.set_xlabel("Count", color=TEXT_COLOR)
    return _style(fig)


# 10. VIOLIN PLOT – crimes per month distribution
def violin_plot(df):
    monthly = df.groupby(['Year', 'Month']).size().reset_index(name='Count')
    monthly = monthly[monthly['Year'] >= 2001]
    fig, ax = plt.subplots(figsize=(10, 5))
    month_names = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    data_per_month = [monthly[monthly['Month'] == m]['Count'].values for m in range(1, 13)]
    parts = ax.violinplot(data_per_month, positions=range(1, 13), showmedians=True)
    for i, pc in enumerate(parts['bodies']):
        pc.set_facecolor(PALETTE[i % len(PALETTE)])
        pc.set_alpha(0.7)
    parts['cmedians'].set_color(TEXT_COLOR)
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(month_names)
    ax.set_title("Monthly Crime Distribution Violin Plot", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    ax.set_xlabel("Month", color=TEXT_COLOR)
    ax.set_ylabel("Crime Count", color=TEXT_COLOR)
    return _style(fig)
