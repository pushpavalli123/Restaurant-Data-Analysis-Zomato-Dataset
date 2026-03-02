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
from collections import Counter

print('=== Rating Text Distribution (Review Sentiment Proxy) ===')
rating_text_counts = df['Rating text'].value_counts()
print(rating_text_counts)

sentiment_map = {
    'Excellent': 'Positive',
    'Very Good': 'Positive',
    'Good':      'Positive',
    'Average':   'Neutral',
    'Poor':      'Negative',
    'Not rated': 'Unrated'
}
df['Sentiment'] = df['Rating text'].map(sentiment_map).fillna('Unrated')

sentiment_counts = df['Sentiment'].value_counts()
print('\n=== Sentiment Category Counts ===')
print(sentiment_counts)

positive_reviews = df[df['Sentiment'] == 'Positive']
negative_reviews = df[df['Sentiment'] == 'Negative']
neutral_reviews  = df[df['Sentiment'] == 'Neutral']

def get_top_keywords(subset, column, n=10):
    words = []
    for val in subset[column].dropna():
        words.extend([w.strip() for w in val.split(',')])
    return Counter(words).most_common(n)

pos_cuisines = get_top_keywords(positive_reviews, 'Cuisines')
neg_cuisines = get_top_keywords(negative_reviews, 'Cuisines')

print('\n=== Top Cuisines in POSITIVE Reviews (Excellent/Very Good/Good) ===')
for cuisine, count in pos_cuisines:
    print(f'  {cuisine}: {count}')

print('\n=== Top Cuisines in NEGATIVE Reviews (Poor) ===')
for cuisine, count in neg_cuisines:
    print(f'  {cuisine}: {count}')

rated_df = df[df['Aggregate rating'] > 0].copy()

bins   = [0, 10, 50, 200, 500, rated_df['Votes'].max() + 1]
labels = ['Very Low\n(1-10)', 'Low\n(11-50)', 'Medium\n(51-200)',
          'High\n(201-500)', 'Very High\n(500+)']
rated_df['Vote Level'] = pd.cut(rated_df['Votes'], bins=bins, labels=labels)

vote_rating = rated_df.groupby('Vote Level', observed=True)['Aggregate rating'].agg(
    ['mean', 'count', 'std']
).round(3)

print('\n=== Avg Rating by Engagement (Vote) Level ===')
print(vote_rating.to_string())

avg_votes_by_sentiment = df[df['Aggregate rating'] > 0].groupby('Rating text')['Votes'].mean().sort_values(ascending=False)
print('\n=== Average Votes by Rating Text ===')
print(avg_votes_by_sentiment.round(1).to_string())

fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Level 3 — Task 1: Restaurant Reviews Analysis',
             fontsize=16, fontweight='bold', y=1.01)

# --- Plot 1: Rating Text Distribution ---
colors_sentiment = {
    'Excellent': '#1a9641',
    'Very Good': '#a6d96a',
    'Good':      '#ffffbf',
    'Average':   '#fdae61',
    'Poor':      '#d7191c',
    'Not rated': '#bdbdbd'
}
ordered_labels = ['Excellent', 'Very Good', 'Good', 'Average', 'Poor', 'Not rated']
ordered_counts = [rating_text_counts.get(l, 0) for l in ordered_labels]
bar_colors     = [colors_sentiment[l] for l in ordered_labels]

bars = axes[0, 0].bar(ordered_labels, ordered_counts, color=bar_colors,
                      edgecolor='white', linewidth=1.2)
axes[0, 0].set_title('Distribution of Rating Text\n(Review Sentiment)', fontweight='bold')
axes[0, 0].set_xlabel('Rating Category')
axes[0, 0].set_ylabel('Number of Restaurants')
axes[0, 0].tick_params(axis='x', rotation=15)
for bar, val in zip(bars, ordered_counts):
    axes[0, 0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 20,
                    str(val), ha='center', va='bottom', fontweight='bold', fontsize=9)

# --- Plot 2: Sentiment Pie Chart ---
sent_colors = {'Positive': '#2ecc71', 'Neutral': '#f39c12',
               'Negative': '#e74c3c', 'Unrated': '#95a5a6'}
sent_vals   = [sentiment_counts.get(k, 0) for k in sent_colors]
sent_labels = [f'{k}\n({v:,})' for k, v in zip(sent_colors.keys(), sent_vals)]

axes[0, 1].pie(sent_vals, labels=sent_labels,
               colors=list(sent_colors.values()),
               autopct='%1.1f%%', startangle=90,
               wedgeprops={'edgecolor': 'white', 'linewidth': 2},
               textprops={'fontsize': 11})
axes[0, 1].set_title('Overall Sentiment Distribution\n(Positive / Neutral / Negative)', fontweight='bold')

# --- Plot 3: Top 10 Cuisines — Positive vs Negative ---
pos_dict = dict(pos_cuisines)
neg_dict = dict(neg_cuisines)
all_keys = list(dict.fromkeys(list(pos_dict.keys()) + list(neg_dict.keys())))[:10]

pos_vals = [pos_dict.get(k, 0) for k in all_keys]
neg_vals = [neg_dict.get(k, 0) for k in all_keys]

x_pos = np.arange(len(all_keys))
w = 0.38
axes[1, 0].bar(x_pos - w/2, pos_vals, w, label='Positive Reviews',
               color='#2ecc71', edgecolor='white')
axes[1, 0].bar(x_pos + w/2, neg_vals, w, label='Negative Reviews',
               color='#e74c3c', edgecolor='white')
axes[1, 0].set_xticks(x_pos)
axes[1, 0].set_xticklabels(all_keys, rotation=35, ha='right', fontsize=9)
axes[1, 0].set_title('Top Cuisines: Positive vs Negative Reviews', fontweight='bold')
axes[1, 0].set_ylabel('Number of Restaurants')
axes[1, 0].legend()

# --- Plot 4: Avg Rating by Vote Level ---
vote_means  = vote_rating['mean'].values
vote_labels = vote_rating.index.tolist()
vote_counts = vote_rating['count'].values

bar_colors4 = ['#e74c3c', '#e67e22', '#f1c40f', '#2ecc71', '#1abc9c']
bars4 = axes[1, 1].bar(vote_labels, vote_means,
                        color=bar_colors4, edgecolor='white', linewidth=1.2)
axes[1, 1].set_title('Avg Rating by Review Engagement Level\n(Votes as Proxy for Review Count)',
                      fontweight='bold')
axes[1, 1].set_xlabel('Number of Votes (Engagement Level)')
axes[1, 1].set_ylabel('Average Rating')
axes[1, 1].set_ylim(0, 5.5)
for bar, mean, count in zip(bars4, vote_means, vote_counts):
    axes[1, 1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                    f'{mean:.2f}\nn={count:,}',
                    ha='center', va='bottom', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('L3_T1_Reviews_Analysis.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L3_T1_Reviews_Analysis.png')

# --- Cell 4 ---
# Highest and lowest votes
max_votes_idx = df['Votes'].idxmax()
min_votes_idx = df['Votes'].idxmin()

print('=== Votes Analysis ===')
print(f'\nRestaurant with MOST votes:')
print(f"  Name: {df.loc[max_votes_idx, 'Restaurant Name']}")
print(f"  Votes: {df.loc[max_votes_idx, 'Votes']}")
print(f"  Rating: {df.loc[max_votes_idx, 'Aggregate rating']}")

print(f'\nRestaurant with FEWEST votes:')
print(f"  Name: {df.loc[min_votes_idx, 'Restaurant Name']}")
print(f"  Votes: {df.loc[min_votes_idx, 'Votes']}")
print(f"  Rating: {df.loc[min_votes_idx, 'Aggregate rating']}")

# Correlation between votes and rating
rated_v = df[df['Aggregate rating'] > 0]
correlation = rated_v['Votes'].corr(rated_v['Aggregate rating'])
print(f'\nCorrelation between Votes and Rating: {correlation:.4f}')

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Scatter plot
axes[0].scatter(rated_v['Votes'], rated_v['Aggregate rating'],
                alpha=0.2, s=10, color='#3498db')
z = np.polyfit(rated_v['Votes'], rated_v['Aggregate rating'], 1)
p = np.poly1d(z)
x_line = np.linspace(rated_v['Votes'].min(), rated_v['Votes'].max(), 300)
axes[0].plot(x_line, p(x_line), 'r-', linewidth=2, label=f'Trend (r={correlation:.3f})')
axes[0].set_title('Votes vs Aggregate Rating', fontweight='bold')
axes[0].set_xlabel('Number of Votes')
axes[0].set_ylabel('Aggregate Rating')
axes[0].legend()

# Distribution of votes (log scale)
axes[1].hist(df['Votes'], bins=50, color='#e67e22', edgecolor='white', log=True)
axes[1].set_title('Distribution of Votes (Log Scale)', fontweight='bold')
axes[1].set_xlabel('Number of Votes')
axes[1].set_ylabel('Frequency (log)')

plt.tight_layout()
plt.savefig('L3_T2_Votes_Analysis.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L3_T2_Votes_Analysis.png')

# --- Cell 5 ---
# Convert Yes/No to 1/0
df['Delivery_Num'] = (df['Has Online delivery'] == 'Yes').astype(int)
df['Booking_Num'] = (df['Has Table booking'] == 'Yes').astype(int)

price_labels = {1: 'Budget (1)', 2: 'Mid-Range (2)', 3: 'Premium (3)', 4: 'Luxury (4)'}

price_service = df.groupby('Price range').agg(
    Online_Delivery_Pct=('Delivery_Num', lambda x: x.mean() * 100),
    Table_Booking_Pct=('Booking_Num', lambda x: x.mean() * 100),
    Count=('Restaurant Name', 'count')
).round(2)

print('=== Price Range vs Services ===')
print(price_service.to_string())

delivery_corr = df['Price range'].corr(df['Delivery_Num'])
booking_corr = df['Price range'].corr(df['Booking_Num'])
print(f'\nCorrelation - Price Range vs Online Delivery: {delivery_corr:.4f}')
print(f'Correlation - Price Range vs Table Booking: {booking_corr:.4f}')

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

x = price_service.index
x_labels = [price_labels[p] for p in x]
width = 0.35

# Grouped bar chart
bars1 = axes[0].bar([i - width/2 for i in range(len(x))],
                    price_service['Online_Delivery_Pct'], width,
                    label='Online Delivery', color='#3498db', edgecolor='white')
bars2 = axes[0].bar([i + width/2 for i in range(len(x))],
                    price_service['Table_Booking_Pct'], width,
                    label='Table Booking', color='#e74c3c', edgecolor='white')

axes[0].set_xticks(range(len(x)))
axes[0].set_xticklabels(x_labels, rotation=15)
axes[0].set_title('Service Availability by Price Range', fontweight='bold')
axes[0].set_ylabel('% of Restaurants Offering Service')
axes[0].legend()
axes[0].set_ylim(0, 100)

for bar in bars1:
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f'{bar.get_height():.0f}%', ha='center', va='bottom', fontsize=9)
for bar in bars2:
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f'{bar.get_height():.0f}%', ha='center', va='bottom', fontsize=9)

# Line chart trend
axes[1].plot(x_labels, price_service['Online_Delivery_Pct'], 'bo-',
             linewidth=2, markersize=8, label='Online Delivery')
axes[1].plot(x_labels, price_service['Table_Booking_Pct'], 'rs-',
             linewidth=2, markersize=8, label='Table Booking')
axes[1].set_title('Service Trend Across Price Ranges', fontweight='bold')
axes[1].set_xlabel('Price Range')
axes[1].set_ylabel('% Restaurants')
axes[1].legend()
axes[1].tick_params(axis='x', rotation=15)
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('L3_T3_Price_Services.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L3_T3_Price_Services.png')
