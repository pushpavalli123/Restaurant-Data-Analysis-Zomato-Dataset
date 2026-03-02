# 🍽️ Restaurant Data Analysis — Zomato Dataset

An end-to-end exploratory and analytical study of 9,551 restaurants across multiple countries, using the Zomato dataset. The project is structured across three progressive levels, each diving deeper into patterns around cuisines, ratings, geography, pricing, and customer engagement.

---

## 📁 Project Structure

```
├── Level-1.ipynb          # Exploratory Data Analysis
├── level2.ipynb           # Intermediate Analysis
├── level3.ipynb           # Advanced Analysis
├── Level1_code.py         # Extracted code — Level 1
├── Level2_code.py         # Extracted code — Level 2
├── Level3_code.py         # Extracted code — Level 3
├── Level1_output.txt      # Outputs — Level 1
├── Level2_output.txt      # Outputs — Level 2
├── Level3_output.txt      # Outputs — Level 3
└── plots/                 # All generated visualizations (PNG)
```

---

## 📊 Dataset

| Property | Details |
|----------|---------|
| Source | Zomato Restaurant Dataset |
| Records | 9,551 restaurants |
| Features | 21 columns |
| Coverage | Multiple countries (India-dominant) |

**Key columns:** Restaurant Name, City, Cuisines, Average Cost for Two, Price Range, Aggregate Rating, Votes, Has Online Delivery, Has Table Booking, Latitude, Longitude

---

## 🔍 Analysis Levels

### Level 1 — Exploratory Data Analysis
- **Top Cuisines** — Identified the 3 most common cuisines and their share across all restaurants
- **City Analysis** — Found the city with the most restaurants vs the city with the highest average rating
- **Price Range Distribution** — Analyzed the spread of restaurants across Budget / Mid-Range / Premium / Luxury tiers
- **Online Delivery** — Measured delivery availability and compared ratings between delivery and non-delivery restaurants

### Level 2 — Intermediate Analysis
- **Restaurant Ratings** — Distribution of aggregate ratings and average vote counts
- **Cuisine Combinations** — Ranked multi-cuisine pairings by frequency and average rating
- **Geographic Analysis** — Mapped restaurant locations using latitude/longitude and identified country-level clusters
- **Restaurant Chains** — Detected chains by repeated names; ranked by outlet count and ratings

### Level 3 — Advanced Analysis
- **Sentiment Analysis** — Used rating text labels (Excellent → Poor) as a sentiment proxy; identified cuisines associated with positive reviews
- **Votes Analysis** — Found the most/least voted restaurants; calculated correlation between votes and ratings
- **Price vs. Services** — Explored how price tier relates to online delivery and table booking availability

---

## 📈 Key Findings

- **North Indian** cuisine is the most common (41.46%), followed by Chinese (28.64%) and Fast Food (20.79%)
- **New Delhi** has the most restaurants (5,473), but **Inner City** has the highest average rating (4.90)
- **46.53%** of restaurants are budget-priced; only 6.14% are luxury
- Only **25.66%** of restaurants offer online delivery — and it doesn't improve ratings
- The most popular cuisine combo is **North Indian + Chinese** (511 restaurants)
- **India accounts for 85.4%** of the dataset (Country Code 1)
- **Cafe Coffee Day** leads all chains with 83 outlets
- Votes and ratings have a moderate positive correlation (**r = 0.409**)
- **Table booking** is almost exclusively a premium/luxury feature (45–47%); online delivery peaks at mid-range (41%)

---

## 🛠️ Tech Stack

- **Python 3**
- **Pandas** — data manipulation and aggregation
- **NumPy** — numerical operations
- **Matplotlib** — custom visualizations
- **Seaborn** — statistical plots

---

## 🚀 Getting Started

```bash
# Clone the repo
git clone https://github.com/your-username/restaurant-data-analysis.git
cd restaurant-data-analysis

# Install dependencies
pip install pandas numpy matplotlib seaborn

# Run any notebook
jupyter notebook Level-1.ipynb
```

---

## 📉 Sample Visualizations

| Task | Chart Type |
|------|-----------|
| Top Cuisines | Horizontal Bar Chart |
| City Analysis | Bar Chart with dual metrics |
| Price Distribution | Pie / Donut Chart |
| Online Delivery | Grouped Bar Chart |
| Rating Distribution | Histogram |
| Cuisine Combinations | Bar Chart |
| Geographic Clusters | Scatter Map |
| Restaurant Chains | Bar Chart |
| Sentiment Analysis | Stacked Bar Chart |
| Votes vs Rating | Scatter Plot with regression |
| Price vs Services | Multi-bar Comparison Chart |

---

## 📌 Notes

- Restaurants with `Aggregate rating = 0` are treated as unrated and excluded from rating-specific analyses
- Cuisine combination analysis only includes restaurants listing more than one cuisine
- Geographic analysis filters out entries with `Latitude = 0` or `Longitude = 0`
- Chain detection is based on exact restaurant name matching (case-sensitive)
