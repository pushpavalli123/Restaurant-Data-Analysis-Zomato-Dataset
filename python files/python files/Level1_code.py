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
cuisines_series = df['Cuisines'].dropna().str.split(', ')
all_cuisines = [cuisine for sublist in cuisines_series for cuisine in sublist]
cuisine_counts = pd.Series(all_cuisines).value_counts()

total_restaurants = len(df)

# Top 3 most common cuisines
top3 = cuisine_counts.head(3)

print('=== Top 3 Most Common Cuisines ===')
for i, (cuisine, count) in enumerate(top3.items(), 1):
    pct = (count / total_restaurants) * 100
    print(f'{i}. {cuisine}: {count} restaurants ({pct:.2f}%)')

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Bar Chart - Top 10 cuisines
top10 = cuisine_counts.head(10)
colors = ['#e74c3c' if i < 3 else '#3498db' for i in range(10)]
axes[0].bar(top10.index, top10.values, color=colors, edgecolor='white', linewidth=0.8)
axes[0].set_title('Top 10 Most Common Cuisines', fontweight='bold')
axes[0].set_xlabel('Cuisine')
axes[0].set_ylabel('Number of Restaurants')
axes[0].tick_params(axis='x', rotation=45)
red_patch = mpatches.Patch(color='#e74c3c', label='Top 3')
blue_patch = mpatches.Patch(color='#3498db', label='Others')
axes[0].legend(handles=[red_patch, blue_patch])

# Pie Chart - Top 3 percentage
top3_pct = [(c / total_restaurants) * 100 for c in top3.values]
others_pct = 100 - sum(top3_pct)
labels = list(top3.index) + ['Others']
sizes = top3_pct + [others_pct]
pie_colors = ['#e74c3c', '#e67e22', '#f1c40f', '#95a5a6']
axes[1].pie(sizes, labels=labels, autopct='%1.1f%%', colors=pie_colors,
            startangle=90, wedgeprops={'edgecolor': 'white', 'linewidth': 1.5})
axes[1].set_title('Top 3 Cuisines - % of All Restaurants', fontweight='bold')

plt.tight_layout()
plt.savefig('L1_T1_Top_Cuisines.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L1_T1_Top_Cuisines.png')

# --- Cell 4 ---
city_counts = df['City'].value_counts()
top_city = city_counts.idxmax()
top_city_count = city_counts.max()

print(f'=== City with Most Restaurants ===')
print(f'City: {top_city} | Restaurants: {top_city_count}')

# Average rating per city (filter out unrated)
rated = df[df['Aggregate rating'] > 0]
city_avg_rating = rated.groupby('City')['Aggregate rating'].mean().sort_values(ascending=False)

best_rated_city = city_avg_rating.idxmax()
best_avg = city_avg_rating.max()

print(f'\n=== City with Highest Average Rating ===')
print(f'City: {best_rated_city} | Avg Rating: {best_avg:.2f}')

print(f'\n=== Top 10 Cities by Average Rating ===')
# Only cities with at least 10 restaurants for reliability
city_restaurant_count = df.groupby('City').size()
qualified_cities = city_restaurant_count[city_restaurant_count >= 10].index
city_avg_qualified = city_avg_rating[city_avg_rating.index.isin(qualified_cities)].head(10)
print(city_avg_qualified.reset_index().rename(columns={'City':'City', 'Aggregate rating':'Avg Rating'}).to_string(index=False))

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Top 10 cities by restaurant count
top10_cities = city_counts.head(10)
bar_colors = ['#e74c3c' if c == top_city else '#3498db' for c in top10_cities.index]
axes[0].barh(top10_cities.index[::-1], top10_cities.values[::-1], color=bar_colors[::-1], edgecolor='white')
axes[0].set_title('Top 10 Cities by Number of Restaurants', fontweight='bold')
axes[0].set_xlabel('Number of Restaurants')

# Top 10 cities by avg rating (qualified)
axes[1].barh(city_avg_qualified.index[::-1], city_avg_qualified.values[::-1],
             color='#2ecc71', edgecolor='white')
axes[1].set_title('Top 10 Cities by Avg Rating (min 10 restaurants)', fontweight='bold')
axes[1].set_xlabel('Average Rating')
axes[1].set_xlim(3.5, 5.0)

plt.tight_layout()
plt.savefig('L1_T2_City_Analysis.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L1_T2_City_Analysis.png')

# --- Cell 5 ---
price_labels = {1: 'Budget (1)', 2: 'Mid-Range (2)', 3: 'Premium (3)', 4: 'Luxury (4)'}
df['Price Range Label'] = df['Price range'].map(price_labels)

price_counts = df['Price range'].value_counts().sort_index()
price_pct = (price_counts / total_restaurants * 100).round(2)

print('=== Price Range Distribution ===')
for pr, cnt in price_counts.items():
    print(f'{price_labels[pr]}: {cnt} restaurants ({price_pct[pr]:.2f}%)')

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Bar Chart / Histogram
bar_colors = ['#3498db', '#2ecc71', '#e67e22', '#e74c3c']
bars = axes[0].bar([price_labels[k] for k in price_counts.index],
                   price_counts.values, color=bar_colors, edgecolor='white', linewidth=1.5, width=0.6)
axes[0].set_title('Price Range Distribution (Histogram)', fontweight='bold')
axes[0].set_xlabel('Price Range')
axes[0].set_ylabel('Number of Restaurants')
axes[0].tick_params(axis='x', rotation=15)
for bar, pct in zip(bars, price_pct.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 20,
                 f'{pct:.1f}%', ha='center', va='bottom', fontweight='bold')

# Pie Chart
axes[1].pie(price_counts.values,
            labels=[price_labels[k] for k in price_counts.index],
            autopct='%1.1f%%', colors=bar_colors,
            startangle=90, wedgeprops={'edgecolor': 'white', 'linewidth': 2})
axes[1].set_title('Price Range Distribution (%)', fontweight='bold')

plt.tight_layout()
plt.savefig('L1_T3_Price_Range.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L1_T3_Price_Range.png')

# --- Cell 6 ---
delivery_counts = df['Has Online delivery'].value_counts()
delivery_pct = (delivery_counts / total_restaurants * 100).round(2)

print('=== Online Delivery Availability ===')
for val, cnt in delivery_counts.items():
    print(f'{val}: {cnt} restaurants ({delivery_pct[val]:.2f}%)')

# Average ratings comparison
avg_rating_delivery = df[df['Aggregate rating'] > 0].groupby('Has Online delivery')['Aggregate rating'].mean()

print(f'\n=== Average Rating Comparison ===')
for val, avg in avg_rating_delivery.items():
    print(f'Online Delivery = {val}: Avg Rating = {avg:.2f}')

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Pie Chart - Online Delivery %
pie_colors = ['#e74c3c', '#2ecc71']
axes[0].pie(delivery_counts.values,
            labels=[f'No ({delivery_pct.get("No", 0):.1f}%)', f'Yes ({delivery_pct.get("Yes", 0):.1f}%)'],
            colors=pie_colors, startangle=90,
            wedgeprops={'edgecolor': 'white', 'linewidth': 2},
            textprops={'fontsize': 13})
axes[0].set_title('Restaurants Offering Online Delivery', fontweight='bold')

# Bar Chart - Average Rating Comparison
categories = avg_rating_delivery.index.tolist()
ratings = avg_rating_delivery.values
bar_colors2 = ['#e74c3c' if c == 'No' else '#2ecc71' for c in categories]
bars2 = axes[1].bar(categories, ratings, color=bar_colors2, width=0.4, edgecolor='white', linewidth=1.5)
axes[1].set_title('Avg Rating: With vs Without Online Delivery', fontweight='bold')
axes[1].set_xlabel('Has Online Delivery')
axes[1].set_ylabel('Average Rating')
axes[1].set_ylim(0, 5.5)
for bar, rating in zip(bars2, ratings):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                 f'{rating:.2f}', ha='center', va='bottom', fontweight='bold', fontsize=13)

plt.tight_layout()
plt.savefig('L1_T4_Online_Delivery.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nChart saved as L1_T4_Online_Delivery.png')
