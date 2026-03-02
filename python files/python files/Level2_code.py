# --- Cell 1 ---
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')


plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 12
sns.set_theme(style='whitegrid')


df = pd.read_csv(r"C:\Users\Harsha\Desktop\AP Livestock\Valli\Dataset cognifyz.csv", encoding='latin-1')

print('Dataset Shape:', df.shape)
print('\nColumns:', df.columns.tolist())
print('\nFirst 3 rows:')
df.head(3)

# --- Cell 2 ---
print('Dataset Info:')
df.info()
print('\nMissing Values:')
print(df.isnull().sum())
print('\nBasic Statistics:')
df.describe()

# --- Cell 3 ---

rated_df = df[df['Aggregate rating'] > 0].copy()

# Rating distribution bins
bins = [0, 1, 2, 3, 4, 5]
labels_bins = ['0-1', '1-2', '2-3', '3-4', '4-5']
rated_df['Rating Range'] = pd.cut(rated_df['Aggregate rating'], bins=bins, labels=labels_bins)
rating_range_counts = rated_df['Rating Range'].value_counts().sort_index()

most_common_range = rating_range_counts.idxmax()
avg_votes = df['Votes'].mean()

print('=== Rating Distribution ===')
for rng, cnt in rating_range_counts.items():
    print(f'{rng}: {cnt} restaurants')

print(f'\nMost Common Rating Range: {most_common_range}')
print(f'Average Number of Votes: {avg_votes:.2f}')

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Histogram of ratings
axes[0].hist(rated_df['Aggregate rating'], bins=20, color='#3498db',
             edgecolor='white', linewidth=0.8)
axes[0].axvline(rated_df['Aggregate rating'].mean(), color='#e74c3c',
                linestyle='--', linewidth=2, label=f'Mean: {rated_df["Aggregate rating"].mean():.2f}')
axes[0].axvline(rated_df['Aggregate rating'].median(), color='#2ecc71',
                linestyle='--', linewidth=2, label=f'Median: {rated_df["Aggregate rating"].median():.2f}')
axes[0].set_title('Distribution of Aggregate Ratings', fontweight='bold')
axes[0].set_xlabel('Rating')
axes[0].set_ylabel('Number of Restaurants')
axes[0].legend()

# Bar chart of rating ranges
range_colors = ['#e74c3c', '#e67e22', '#f1c40f', '#2ecc71', '#27ae60']
bars = axes[1].bar(rating_range_counts.index.astype(str), rating_range_counts.values,
                   color=range_colors, edgecolor='white', linewidth=1.5)
axes[1].set_title('Restaurants by Rating Range', fontweight='bold')
axes[1].set_xlabel('Rating Range')
axes[1].set_ylabel('Number of Restaurants')
for bar, val in zip(bars, rating_range_counts.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
                 str(val), ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('L2_T1_Ratings.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L2_T1_Ratings.png')

# --- Cell 4 ---

# Only keep multi-cuisine restaurants
combo_df = df[df['Cuisines'].str.contains(',', na=False)].copy()

# Count combinations
combo_counts = combo_df['Cuisines'].value_counts()
top10_combos = combo_counts.head(10)

print('=== Top 10 Most Common Cuisine Combinations ===')
for i, (combo, cnt) in enumerate(top10_combos.items(), 1):
    print(f'{i}. {combo}: {cnt}')

# Average rating per top combo
rated_combo = df[df['Aggregate rating'] > 0]
combo_ratings = rated_combo.groupby('Cuisines')['Aggregate rating'].agg(['mean', 'count'])
combo_ratings = combo_ratings[combo_ratings['count'] >= 5].sort_values('mean', ascending=False)

print(f'\n=== Top 10 Cuisine Combos by Average Rating (min 5 restaurants) ===')
top_rated_combos = combo_ratings.head(10)
for combo, row in top_rated_combos.iterrows():
    print(f'{combo}: Avg={row["mean"]:.2f}, Count={int(row["count"])}')

# Visualization
fig, axes = plt.subplots(2, 1, figsize=(14, 12))

# Top 10 Most Common Combos
short_labels = [c[:40] + '...' if len(c) > 40 else c for c in top10_combos.index]
axes[0].barh(range(len(short_labels)), top10_combos.values, color='#3498db', edgecolor='white')
axes[0].set_yticks(range(len(short_labels)))
axes[0].set_yticklabels(short_labels[::-1][::-1])
axes[0].invert_yaxis()
axes[0].set_title('Top 10 Most Common Cuisine Combinations', fontweight='bold')
axes[0].set_xlabel('Number of Restaurants')

# Top rated combos
top_r = combo_ratings.head(10)
short_labels2 = [c[:40] + '...' if len(c) > 40 else c for c in top_r.index]
axes[1].barh(range(len(short_labels2)), top_r['mean'].values, color='#2ecc71', edgecolor='white')
axes[1].set_yticks(range(len(short_labels2)))
axes[1].set_yticklabels(short_labels2[::-1][::-1])
axes[1].invert_yaxis()
axes[1].set_title('Top 10 Cuisine Combos by Average Rating', fontweight='bold')
axes[1].set_xlabel('Average Rating')
axes[1].set_xlim(3.5, 5.2)

plt.tight_layout()
plt.savefig('L2_T2_Cuisine_Combos.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L2_T2_Cuisine_Combos.png')

# --- Cell 5 ---
from matplotlib.colors import Normalize

geo_df = df.dropna(subset=['Latitude', 'Longitude']).copy()
geo_df = geo_df[(geo_df['Latitude'] != 0) & (geo_df['Longitude'] != 0)]
print(f'Restaurants with valid coordinates: {len(geo_df)}')

city_agg = geo_df.groupby('City').agg(
    Lat=('Latitude', 'mean'),
    Lon=('Longitude', 'mean'),
    Count=('Restaurant Name', 'count'),
    AvgRating=('Aggregate rating', lambda x: x[x > 0].mean()),
).dropna().reset_index()

fig, axes = plt.subplots(1, 2, figsize=(16, 7))

norm = Normalize(vmin=2.5, vmax=5.0)
cmap = plt.cm.RdYlGn
size_scale = lambda c: np.clip(np.log1p(c) * 20, 20, 1200)

# ── Plot 1: Global View ────────────────────────────────────────────────────
sc = axes[0].scatter(
    city_agg['Lon'], city_agg['Lat'],
    s=size_scale(city_agg['Count']),
    c=city_agg['AvgRating'],
    cmap=cmap, norm=norm,
    alpha=0.8, edgecolors='white', linewidths=0.5
)
plt.colorbar(sc, ax=axes[0], label='Avg Rating')

for _, row in city_agg.nlargest(8, 'Count').iterrows():
    axes[0].annotate(row['City'], xy=(row['Lon'], row['Lat']),
                     xytext=(6, 4), textcoords='offset points',
                     fontsize=7.5, fontweight='bold',
                     bbox=dict(boxstyle='round,pad=0.2', fc='white', alpha=0.6, ec='none'))

axes[0].set_title('Global Restaurant Distribution\nBubble Size = Count  |  Color = Avg Rating',
                  fontweight='bold', fontsize=12)
axes[0].set_xlabel('Longitude')
axes[0].set_ylabel('Latitude')
axes[0].set_facecolor('#EFF6FF')
axes[0].grid(True, alpha=0.3)

for count, label in [(20, '20'), (200, '200'), (1000, '1,000'), (5000, '5,000+')]:
    axes[0].scatter([], [], s=size_scale(count), c='steelblue',
                    alpha=0.7, edgecolors='white', linewidths=0.4, label=label)
axes[0].legend(title='No. of Restaurants', loc='lower left', fontsize=8, title_fontsize=8)

# ── Plot 2: India Zoom ─────────────────────────────────────────────────────
india = city_agg[
    (city_agg['Lon'] >= 65) & (city_agg['Lon'] <= 98) &
    (city_agg['Lat'] >= 7)  & (city_agg['Lat'] <= 38)
]

sc2 = axes[1].scatter(
    india['Lon'], india['Lat'],
    s=size_scale(india['Count']),
    c=india['AvgRating'],
    cmap=cmap, norm=norm,
    alpha=0.85, edgecolors='white', linewidths=0.5
)
plt.colorbar(sc2, ax=axes[1], label='Avg Rating')

for _, row in india.iterrows():
    axes[1].annotate(row['City'], xy=(row['Lon'], row['Lat']),
                     xytext=(5, 3), textcoords='offset points',
                     fontsize=6.5,
                     bbox=dict(boxstyle='round,pad=0.15', fc='white', alpha=0.5, ec='none'))

axes[1].set_title('India — Restaurant Clusters (Zoomed)\nBubble Size = Count  |  Color = Avg Rating',
                  fontweight='bold', fontsize=12)
axes[1].set_xlabel('Longitude')
axes[1].set_ylabel('Latitude')
axes[1].set_facecolor('#EFF6FF')
axes[1].grid(True, alpha=0.3)
axes[1].set_xlim(66, 97)
axes[1].set_ylim(8, 37)

plt.suptitle('Level 2 — Task 3: Geographic Analysis of Restaurants',
             fontsize=14, fontweight='bold', y=1.01)

plt.tight_layout()
plt.savefig('L2_T3_Geographic.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L2_T3_Geographic.png')

print('\n=== Restaurant Clusters by Country Code ===')
print(geo_df['Country Code'].value_counts().head(10).to_string())

# --- Cell 6 ---

# Restaurant chains = same name appearing more than once
name_counts = df['Restaurant Name'].value_counts()
chains = name_counts[name_counts > 1]

print(f'=== Restaurant Chain Analysis ===')
print(f'Total unique restaurant names: {name_counts.shape[0]}')
print(f'Number of chains (appearing >1 time): {len(chains)}')
print(f'Total chain outlets: {chains.sum()}')
print(f'\nTop 15 Chains by Number of Outlets:')
print(chains.head(15).to_string())

# Ratings and Votes analysis for top chains
top_chain_names = chains.head(15).index
chain_df = df[df['Restaurant Name'].isin(top_chain_names)]
chain_analysis = chain_df.groupby('Restaurant Name').agg(
    Outlets=('Restaurant Name', 'count'),
    Avg_Rating=('Aggregate rating', lambda x: x[x > 0].mean()),
    Total_Votes=('Votes', 'sum'),
    Avg_Votes=('Votes', 'mean')
).sort_values('Outlets', ascending=False)

print('\n=== Top Chain Statistics ===')
print(chain_analysis.round(2).to_string())

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(16, 7))

# Top chains by outlets
top15 = chain_analysis.head(15).sort_values('Outlets')
axes[0].barh(top15.index, top15['Outlets'], color='#3498db', edgecolor='white')
axes[0].set_title('Top 15 Restaurant Chains by Outlets', fontweight='bold')
axes[0].set_xlabel('Number of Outlets')

# Avg Rating of top chains
top15_rated = chain_analysis.dropna(subset=['Avg_Rating']).sort_values('Avg_Rating', ascending=True).tail(15)
colors_rated = ['#e74c3c' if r < 3.5 else '#f1c40f' if r < 4 else '#2ecc71'
                for r in top15_rated['Avg_Rating']]
axes[1].barh(top15_rated.index, top15_rated['Avg_Rating'], color=colors_rated, edgecolor='white')
axes[1].set_title('Top 15 Chains by Average Rating', fontweight='bold')
axes[1].set_xlabel('Average Rating')
axes[1].set_xlim(0, 5.5)
for i, (val, name) in enumerate(zip(top15_rated['Avg_Rating'], top15_rated.index)):
    axes[1].text(val + 0.05, i, f'{val:.2f}', va='center', fontsize=9)

plt.tight_layout()
plt.savefig('L2_T4_Chains.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L2_T4_Chains.png')
