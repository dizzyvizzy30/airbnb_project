"""
Santa Barbara Short-Term Rental Bookings Analysis
This script analyzes historical bookings data and forecasted bookings,
generating visualizations and analytical insights.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import numpy as np

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (15, 10)

# ============================================================================
# PART 1: DATA PREPARATION
# ============================================================================

print("=" * 80)
print("PART 1: DATA PREPARATION")
print("=" * 80)

# Load the datasets
bookings_df = pd.read_csv('data/raw/bookings.csv')
predictions_df = pd.read_csv('data/raw/predictions.csv')

print(f"\nHistorical bookings data shape: {bookings_df.shape}")
print(f"Forecast data shape: {predictions_df.shape}")

# Convert Date columns to datetime objects
bookings_df['Date'] = pd.to_datetime(bookings_df['Date'], format='%d-%b-%y')
predictions_df['Date'] = pd.to_datetime(predictions_df['Date'], format='%d-%b-%y')

# Rename columns for consistency
bookings_df = bookings_df.rename(columns={'Bookings': 'Bookings_Historical'})
predictions_df = predictions_df.rename(columns={'Bookings Forecast': 'Bookings_Forecast'})

# Add time-based features to both datasets
bookings_df['Year'] = bookings_df['Date'].dt.year
bookings_df['Quarter'] = bookings_df['Date'].dt.quarter
bookings_df['Month'] = bookings_df['Date'].dt.month
bookings_df['Month_Name'] = bookings_df['Date'].dt.strftime('%Y-%m')
bookings_df['DayOfWeek'] = bookings_df['Date'].dt.day_name()
bookings_df['DayOfWeek_Num'] = bookings_df['Date'].dt.dayofweek

predictions_df['Year'] = predictions_df['Date'].dt.year
predictions_df['Quarter'] = predictions_df['Date'].dt.quarter
predictions_df['Month'] = predictions_df['Date'].dt.month
predictions_df['Month_Name'] = predictions_df['Date'].dt.strftime('%Y-%m')
predictions_df['DayOfWeek'] = predictions_df['Date'].dt.day_name()

# Create Year-Quarter labels for better visualization
bookings_df['Year_Quarter'] = bookings_df['Year'].astype(str) + '-Q' + bookings_df['Quarter'].astype(str)
predictions_df['Year_Quarter'] = predictions_df['Year'].astype(str) + '-Q' + predictions_df['Quarter'].astype(str)

print(f"\nHistorical data date range: {bookings_df['Date'].min()} to {bookings_df['Date'].max()}")
print(f"Forecast data date range: {predictions_df['Date'].min()} to {predictions_df['Date'].max()}")

# ============================================================================
# PART 2: VISUALIZATIONS
# ============================================================================

print("\n" + "=" * 80)
print("PART 2: GENERATING VISUALIZATIONS")
print("=" * 80)

fig = plt.figure(figsize=(18, 12))

# ----------------------------------------------------------------------------
# Chart 1: Annual Average
# ----------------------------------------------------------------------------
ax1 = plt.subplot(3, 2, 1)
annual_avg = bookings_df.groupby('Year')['Bookings_Historical'].mean()
annual_avg.plot(kind='bar', ax=ax1, color='steelblue', edgecolor='black')
ax1.set_title('Chart 1: Annual Average Daily Bookings', fontsize=14, fontweight='bold')
ax1.set_xlabel('Year', fontsize=12)
ax1.set_ylabel('Average Daily Bookings', fontsize=12)
ax1.set_xticklabels(ax1.get_xticklabels(), rotation=0)
ax1.grid(axis='y', alpha=0.3)

# Add value labels on bars
for i, v in enumerate(annual_avg):
    ax1.text(i, v + 2, f'{v:.1f}', ha='center', va='bottom', fontweight='bold')

# ----------------------------------------------------------------------------
# Chart 2: Quarterly Average (Historical vs Forecast)
# ----------------------------------------------------------------------------
ax2 = plt.subplot(3, 2, 2)
quarterly_hist = bookings_df.groupby('Year_Quarter')['Bookings_Historical'].mean()
quarterly_forecast = predictions_df.groupby('Year_Quarter')['Bookings_Forecast'].mean()

# Create x-axis positions
x_positions = range(len(quarterly_hist) + len(quarterly_forecast))
all_quarters = list(quarterly_hist.index) + list(quarterly_forecast.index)

# Plot historical data
ax2.plot(range(len(quarterly_hist)), quarterly_hist.values,
         marker='o', linewidth=2, color='steelblue', label='Historical', markersize=8)

# Plot forecast data
forecast_start = len(quarterly_hist)
ax2.plot(range(forecast_start, forecast_start + len(quarterly_forecast)),
         quarterly_forecast.values,
         marker='s', linewidth=2, color='coral', label='Forecast', markersize=8, linestyle='--')

ax2.set_title('Chart 2: Quarterly Average Daily Bookings', fontsize=14, fontweight='bold')
ax2.set_xlabel('Quarter', fontsize=12)
ax2.set_ylabel('Average Daily Bookings', fontsize=12)
ax2.set_xticks(x_positions)
ax2.set_xticklabels(all_quarters, rotation=45, ha='right')
ax2.legend(loc='best', fontsize=10)
ax2.grid(alpha=0.3)

# ----------------------------------------------------------------------------
# Chart 3: Monthly Average (Historical vs Forecast)
# ----------------------------------------------------------------------------
ax3 = plt.subplot(3, 2, 3)
monthly_hist = bookings_df.groupby('Month_Name')['Bookings_Historical'].mean()
monthly_forecast = predictions_df.groupby('Month_Name')['Bookings_Forecast'].mean()

# Plot both series
x_positions = range(len(monthly_hist) + len(monthly_forecast))
all_months = list(monthly_hist.index) + list(monthly_forecast.index)

ax3.plot(range(len(monthly_hist)), monthly_hist.values,
         marker='o', linewidth=2, color='steelblue', label='Historical', markersize=6)
ax3.plot(range(len(monthly_hist), len(monthly_hist) + len(monthly_forecast)),
         monthly_forecast.values,
         marker='s', linewidth=2, color='coral', label='Forecast', markersize=6, linestyle='--')

ax3.set_title('Chart 3: Monthly Average Daily Bookings', fontsize=14, fontweight='bold')
ax3.set_xlabel('Month', fontsize=12)
ax3.set_ylabel('Average Daily Bookings', fontsize=12)
ax3.set_xticks(x_positions)
ax3.set_xticklabels(all_months, rotation=90, ha='right', fontsize=8)
ax3.legend(loc='best', fontsize=10)
ax3.grid(alpha=0.3)

# ----------------------------------------------------------------------------
# Chart 4: Daily Trend (Historical vs Forecast)
# ----------------------------------------------------------------------------
ax4 = plt.subplot(3, 2, 4)
ax4.plot(bookings_df['Date'], bookings_df['Bookings_Historical'],
         linewidth=1, color='steelblue', label='Historical', alpha=0.8)
ax4.plot(predictions_df['Date'], predictions_df['Bookings_Forecast'],
         linewidth=1, color='coral', label='Forecast', alpha=0.8, linestyle='--')

# Add confidence interval for forecast
ax4.fill_between(predictions_df['Date'],
                  predictions_df['Lower Bound'],
                  predictions_df['Upper Bound'],
                  alpha=0.2, color='coral', label='Forecast CI')

ax4.set_title('Chart 4: Daily Bookings Trend', fontsize=14, fontweight='bold')
ax4.set_xlabel('Date', fontsize=12)
ax4.set_ylabel('Daily Bookings', fontsize=12)
ax4.legend(loc='best', fontsize=10)
ax4.grid(alpha=0.3)

# ----------------------------------------------------------------------------
# Chart 5: Day of Week Average (Historical only)
# ----------------------------------------------------------------------------
ax5 = plt.subplot(3, 2, 5)
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
day_of_week_avg = bookings_df.groupby('DayOfWeek')['Bookings_Historical'].mean().reindex(day_order)

colors = ['#1f77b4' if day in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
          else '#ff7f0e' for day in day_order]
day_of_week_avg.plot(kind='bar', ax=ax5, color=colors, edgecolor='black')

ax5.set_title('Chart 5: Average Daily Bookings by Day of Week (Historical)',
              fontsize=14, fontweight='bold')
ax5.set_xlabel('Day of Week', fontsize=12)
ax5.set_ylabel('Average Daily Bookings', fontsize=12)
ax5.set_xticklabels(ax5.get_xticklabels(), rotation=45, ha='right')
ax5.grid(axis='y', alpha=0.3)

# Add value labels on bars
for i, v in enumerate(day_of_week_avg):
    ax5.text(i, v + 2, f'{v:.1f}', ha='center', va='bottom', fontweight='bold', fontsize=9)

plt.tight_layout()
plt.savefig('data/output/bookings_analysis.png', dpi=300, bbox_inches='tight')
print("\nVisualizations saved to: data/output/bookings_analysis.png")
plt.show()

# ============================================================================
# PART 3: ANALYTICAL QUESTIONS
# ============================================================================

print("\n" + "=" * 80)
print("PART 3: ANALYTICAL INSIGHTS")
print("=" * 80)

print("\n" + "-" * 80)
print("QUESTION 1: PATTERNS IN SHORT-TERM RENTAL BOOKINGS")
print("-" * 80)
print("""
Based on the five charts, the following general patterns are observed:

1. SEASONALITY:
   - Strong seasonal patterns are evident in the monthly and quarterly charts.
   - Summer months (June-August, Q3) show significantly higher booking volumes.
   - Winter months show lower booking activity, which is typical for beach/vacation
     destinations like Santa Barbara.

2. WEEKLY PATTERNS:
   - The Day of Week chart shows that weekends (Saturday and Sunday) have higher
     average bookings compared to weekdays.
   - Friday also shows elevated bookings, suggesting people book for weekend stays.
   - Midweek days (Tuesday-Thursday) have the lowest booking volumes.

3. OVERALL TREND:
   - The daily trend chart shows consistent year-over-year patterns with seasonal
     peaks and troughs.
   - There appears to be some growth in booking volumes from 2021 to 2022.
   - The forecast suggests continued seasonal patterns with summer peaks.

4. VOLATILITY:
   - Daily bookings show considerable day-to-day variation (visible in Chart 4).
   - The confidence interval in the forecast is quite wide, indicating uncertainty
     in the predictions.
""")

print("\n" + "-" * 80)
print("QUESTION 2: ANNUAL TREND DISCREPANCY")
print("-" * 80)

# Calculate actual data coverage
data_2021 = bookings_df[bookings_df['Year'] == 2021]
data_2022 = bookings_df[bookings_df['Year'] == 2022]
data_2023 = bookings_df[bookings_df['Year'] == 2023]

days_2021 = len(data_2021)
days_2022 = len(data_2022)
days_2023 = len(data_2023)

print(f"""
The "Annual Average" chart is MISLEADING for the following reasons:

1. INCOMPLETE DATA COVERAGE:
   - 2021: Only {days_2021} days of data (July 2 - Dec 31), missing {365 - days_2021} days
   - 2022: Complete year with {days_2022} days
   - 2023: Only {days_2023} days of data (Jan 1 - Jul 2), missing {365 - days_2023} days

2. SEASONAL BIAS:
   - 2021 data starts in July (peak summer season) and includes mostly high-booking
     months (July-December includes summer and holiday seasons).
   - 2023 data ends in early July, capturing primarily the first half of the year,
     which includes winter/spring months with typically lower bookings.
   - This creates an artificial appearance that 2021 had higher bookings and 2023
     had lower bookings, when in reality we're just measuring different seasonal periods.

3. CORRECT INTERPRETATION:
   - The apparent decline from 2021 ({annual_avg[2021]:.1f}) to 2023 ({annual_avg[2023]:.1f})
     is NOT a true trend.
   - It's primarily an artifact of comparing summer/fall 2021 against winter/spring 2023.
   - To properly compare years, we need complete 12-month periods or compare identical
     time periods across years.

RECOMMENDATION: For accurate year-over-year comparison, analyze only the months present
in all years (e.g., July-December for 2021-2022 comparison).
""")

print("\n" + "-" * 80)
print("QUESTION 3: QUARTER 3 DISCREPANCY")
print("-" * 80)

# Analyze Q3 data
q3_2021 = bookings_df[(bookings_df['Year'] == 2021) & (bookings_df['Quarter'] == 3)]['Bookings_Historical'].mean()
q3_2022 = bookings_df[(bookings_df['Year'] == 2022) & (bookings_df['Quarter'] == 3)]['Bookings_Historical'].mean()
q3_2023_hist = bookings_df[(bookings_df['Year'] == 2023) & (bookings_df['Quarter'] == 3)]['Bookings_Historical'].mean()
q3_2023_forecast = predictions_df[(predictions_df['Year'] == 2023) & (predictions_df['Quarter'] == 3)]['Bookings_Forecast'].mean()

# Check which months are in historical Q3 2023
q3_2023_hist_data = bookings_df[(bookings_df['Year'] == 2023) & (bookings_df['Quarter'] == 3)]
hist_q3_months = q3_2023_hist_data['Month'].unique()

# Check forecast Q3 2023
q3_2023_forecast_data = predictions_df[(predictions_df['Year'] == 2023) & (predictions_df['Quarter'] == 3)]
forecast_q3_months = q3_2023_forecast_data['Month'].unique()

print(f"""
The large discrepancy in Q3 2023 between Historical and Forecasted data is due to
INCOMPLETE MONTH COVERAGE in the historical data:

1. HISTORICAL Q3 AVERAGES:
   - Q3 2021 (July-Sept): {q3_2021:.1f} average daily bookings
   - Q3 2022 (July-Sept): {q3_2022:.1f} average daily bookings
   - Q3 2023 (Historical): {q3_2023_hist:.1f} average daily bookings

2. FORECAST Q3 2023:
   - Q3 2023 (Forecast): {q3_2023_forecast:.1f} average daily bookings

3. THE ROOT CAUSE:
   - Historical data for 2023 Q3 only includes: {sorted(hist_q3_months)} (partial July only - just 2 days)
   - Forecast data for 2023 Q3 includes: {sorted(forecast_q3_months)} (complete July-Sept)

4. WHY THE DISCREPANCY EXISTS:
   - The historical Q3 2023 average is based on only {len(q3_2023_hist_data)} days (July 1-2).
   - These early July days happen to have booking values around {q3_2023_hist:.0f}.
   - The forecast Q3 average includes the full quarter (July-Sept), capturing the entire
     summer season variation.
   - The forecast model predicts higher average bookings ({q3_2023_forecast:.1f}) for the
     complete Q3 period, which is consistent with historical Q3 patterns from 2021-2022.

5. CONCLUSION:
   - The discrepancy is NOT because the forecast is wrong or unusual.
   - It's because we're comparing 2 days of actual data against 92 days of forecasted data.
   - The forecast Q3 2023 average ({q3_2023_forecast:.1f}) is actually very consistent with
     historical Q3 patterns from previous years ({q3_2021:.1f} and {q3_2022:.1f}).
""")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE")
print("=" * 80)
