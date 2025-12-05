"""
Generate Word Document Report for Santa Barbara Bookings Analysis
Creates a comprehensive Word document with all visualizations and analytical answers
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

try:
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    print("Installing required package: python-docx")
    import subprocess
    subprocess.check_call(['pip', 'install', 'python-docx'])
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH

# Set style for plots
sns.set_style("whitegrid")

print("=" * 80)
print("GENERATING SANTA BARBARA BOOKINGS ANALYSIS REPORT")
print("=" * 80)

# ============================================================================
# PART 1: LOAD AND PREPARE DATA
# ============================================================================
print("\n[1/3] Loading and preparing data...")

bookings_df = pd.read_csv('data/raw/bookings.csv')
predictions_df = pd.read_csv('data/raw/predictions.csv')

# Convert Date columns to datetime
bookings_df['Date'] = pd.to_datetime(bookings_df['Date'], format='%d-%b-%y')
predictions_df['Date'] = pd.to_datetime(predictions_df['Date'], format='%d-%b-%y')

# Rename columns
bookings_df = bookings_df.rename(columns={'Bookings': 'Bookings_Historical'})
predictions_df = predictions_df.rename(columns={'Bookings Forecast': 'Bookings_Forecast'})

# Add time-based features
bookings_df['Year'] = bookings_df['Date'].dt.year
bookings_df['Quarter'] = bookings_df['Date'].dt.quarter
bookings_df['Month'] = bookings_df['Date'].dt.month
bookings_df['Month_Name'] = bookings_df['Date'].dt.strftime('%Y-%m')
bookings_df['DayOfWeek'] = bookings_df['Date'].dt.day_name()
bookings_df['DayOfWeek_Num'] = bookings_df['Date'].dt.dayofweek
bookings_df['Year_Quarter'] = bookings_df['Year'].astype(str) + '-Q' + bookings_df['Quarter'].astype(str)

predictions_df['Year'] = predictions_df['Date'].dt.year
predictions_df['Quarter'] = predictions_df['Date'].dt.quarter
predictions_df['Month'] = predictions_df['Date'].dt.month
predictions_df['Month_Name'] = predictions_df['Date'].dt.strftime('%Y-%m')
predictions_df['DayOfWeek'] = predictions_df['Date'].dt.day_name()
predictions_df['Year_Quarter'] = predictions_df['Year'].astype(str) + '-Q' + predictions_df['Quarter'].astype(str)

print("   Data loaded successfully!")
print(f"   Historical data: {bookings_df['Date'].min()} to {bookings_df['Date'].max()}")
print(f"   Forecast data: {predictions_df['Date'].min()} to {predictions_df['Date'].max()}")

# ============================================================================
# PART 2: GENERATE INDIVIDUAL PLOTS
# ============================================================================
print("\n[2/3] Generating visualizations...")

# Chart 1: Annual Average
print("   - Creating Chart 1: Annual Average")
fig1, ax1 = plt.subplots(figsize=(10, 6))
annual_avg = bookings_df.groupby('Year')['Bookings_Historical'].mean()
annual_avg.plot(kind='bar', ax=ax1, color='steelblue', edgecolor='black')
ax1.set_title('Chart 1: Annual Average Daily Bookings', fontsize=16, fontweight='bold', pad=20)
ax1.set_xlabel('Year', fontsize=13)
ax1.set_ylabel('Average Daily Bookings', fontsize=13)
ax1.set_xticklabels(ax1.get_xticklabels(), rotation=0)
ax1.grid(axis='y', alpha=0.3)
for i, v in enumerate(annual_avg):
    ax1.text(i, v + 2, f'{v:.1f}', ha='center', va='bottom', fontweight='bold')
plt.tight_layout()
plt.savefig('data/output/chart1_annual_average.png', dpi=300, bbox_inches='tight')
plt.close()

# Chart 2: Quarterly Average
print("   - Creating Chart 2: Quarterly Average")
fig2, ax2 = plt.subplots(figsize=(12, 6))
quarterly_hist = bookings_df.groupby('Year_Quarter')['Bookings_Historical'].mean()
quarterly_forecast = predictions_df.groupby('Year_Quarter')['Bookings_Forecast'].mean()
x_positions = range(len(quarterly_hist) + len(quarterly_forecast))
all_quarters = list(quarterly_hist.index) + list(quarterly_forecast.index)

ax2.plot(range(len(quarterly_hist)), quarterly_hist.values,
         marker='o', linewidth=2.5, color='steelblue', label='Historical', markersize=8)
forecast_start = len(quarterly_hist)
ax2.plot(range(forecast_start, forecast_start + len(quarterly_forecast)),
         quarterly_forecast.values,
         marker='s', linewidth=2.5, color='coral', label='Forecast', markersize=8, linestyle='--')
ax2.set_title('Chart 2: Quarterly Average Daily Bookings', fontsize=16, fontweight='bold', pad=20)
ax2.set_xlabel('Quarter', fontsize=13)
ax2.set_ylabel('Average Daily Bookings', fontsize=13)
ax2.set_xticks(x_positions)
ax2.set_xticklabels(all_quarters, rotation=45, ha='right')
ax2.legend(loc='best', fontsize=11)
ax2.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('data/output/chart2_quarterly_average.png', dpi=300, bbox_inches='tight')
plt.close()

# Chart 3: Monthly Average
print("   - Creating Chart 3: Monthly Average")
fig3, ax3 = plt.subplots(figsize=(14, 6))
monthly_hist = bookings_df.groupby('Month_Name')['Bookings_Historical'].mean()
monthly_forecast = predictions_df.groupby('Month_Name')['Bookings_Forecast'].mean()
x_positions = range(len(monthly_hist) + len(monthly_forecast))
all_months = list(monthly_hist.index) + list(monthly_forecast.index)

ax3.plot(range(len(monthly_hist)), monthly_hist.values,
         marker='o', linewidth=2.5, color='steelblue', label='Historical', markersize=7)
ax3.plot(range(len(monthly_hist), len(monthly_hist) + len(monthly_forecast)),
         monthly_forecast.values,
         marker='s', linewidth=2.5, color='coral', label='Forecast', markersize=7, linestyle='--')
ax3.set_title('Chart 3: Monthly Average Daily Bookings', fontsize=16, fontweight='bold', pad=20)
ax3.set_xlabel('Month', fontsize=13)
ax3.set_ylabel('Average Daily Bookings', fontsize=13)
ax3.set_xticks(x_positions)
ax3.set_xticklabels(all_months, rotation=90, ha='right', fontsize=9)
ax3.legend(loc='best', fontsize=11)
ax3.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('data/output/chart3_monthly_average.png', dpi=300, bbox_inches='tight')
plt.close()

# Chart 4: Daily Trend
print("   - Creating Chart 4: Daily Trend")
fig4, ax4 = plt.subplots(figsize=(14, 6))
ax4.plot(bookings_df['Date'], bookings_df['Bookings_Historical'],
         linewidth=1.5, color='steelblue', label='Historical', alpha=0.8)
ax4.plot(predictions_df['Date'], predictions_df['Bookings_Forecast'],
         linewidth=1.5, color='coral', label='Forecast', alpha=0.8, linestyle='--')
ax4.fill_between(predictions_df['Date'],
                  predictions_df['Lower Bound'],
                  predictions_df['Upper Bound'],
                  alpha=0.2, color='coral', label='Forecast Confidence Interval')
ax4.set_title('Chart 4: Daily Bookings Trend', fontsize=16, fontweight='bold', pad=20)
ax4.set_xlabel('Date', fontsize=13)
ax4.set_ylabel('Daily Bookings', fontsize=13)
ax4.legend(loc='best', fontsize=11)
ax4.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('data/output/chart4_daily_trend.png', dpi=300, bbox_inches='tight')
plt.close()

# Chart 5: Day of Week
print("   - Creating Chart 5: Day of Week Average")
fig5, ax5 = plt.subplots(figsize=(10, 6))
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
day_of_week_avg = bookings_df.groupby('DayOfWeek')['Bookings_Historical'].mean().reindex(day_order)
colors = ['#1f77b4' if day in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
          else '#ff7f0e' for day in day_order]
day_of_week_avg.plot(kind='bar', ax=ax5, color=colors, edgecolor='black')
ax5.set_title('Chart 5: Average Daily Bookings by Day of Week (Historical)',
              fontsize=16, fontweight='bold', pad=20)
ax5.set_xlabel('Day of Week', fontsize=13)
ax5.set_ylabel('Average Daily Bookings', fontsize=13)
ax5.set_xticklabels(ax5.get_xticklabels(), rotation=45, ha='right')
ax5.grid(axis='y', alpha=0.3)
for i, v in enumerate(day_of_week_avg):
    ax5.text(i, v + 2, f'{v:.1f}', ha='center', va='bottom', fontweight='bold', fontsize=10)
plt.tight_layout()
plt.savefig('data/output/chart5_day_of_week.png', dpi=300, bbox_inches='tight')
plt.close()

print("   All visualizations created successfully!")

# ============================================================================
# PART 3: CALCULATE STATISTICS FOR ANSWERS
# ============================================================================
print("\n[3/3] Creating Word document...")

# Question 2 statistics
data_2021 = bookings_df[bookings_df['Year'] == 2021]
data_2022 = bookings_df[bookings_df['Year'] == 2022]
data_2023 = bookings_df[bookings_df['Year'] == 2023]

# Question 3 statistics
q3_2021 = bookings_df[(bookings_df['Year'] == 2021) & (bookings_df['Quarter'] == 3)]
q3_2022 = bookings_df[(bookings_df['Year'] == 2022) & (bookings_df['Quarter'] == 3)]
q3_2023_hist = bookings_df[(bookings_df['Year'] == 2023) & (bookings_df['Quarter'] == 3)]
q3_2023_forecast = predictions_df[(predictions_df['Year'] == 2023) & (predictions_df['Quarter'] == 3)]

# ============================================================================
# PART 4: CREATE WORD DOCUMENT
# ============================================================================

doc = Document()

# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)

# Title
title = doc.add_heading('Santa Barbara Short-Term Rental Bookings Analysis', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Subtitle
subtitle = doc.add_paragraph('Data Analysis Assignment Report')
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.runs[0].font.size = Pt(14)
subtitle.runs[0].font.italic = True

doc.add_paragraph()  # Spacing

# Introduction
doc.add_heading('Executive Summary', 1)
intro = doc.add_paragraph(
    'This report presents a comprehensive analysis of short-term rental bookings in Santa Barbara, '
    'examining historical data from July 2, 2021 to July 2, 2023, and forecasted data from '
    'July 3, 2023 to January 1, 2024. The analysis includes five key visualizations and addresses '
    'three analytical questions regarding booking patterns, trends, and forecasting accuracy.'
)

doc.add_page_break()

# ============================================================================
# VISUALIZATIONS SECTION
# ============================================================================
doc.add_heading('Part 1: Visualizations', 1)

# Chart 1
doc.add_heading('Chart 1: Annual Average Daily Bookings', 2)
doc.add_paragraph(
    'This chart displays the average number of daily bookings for each year in the historical dataset. '
    'Note that 2021 and 2023 contain partial year data, which affects the interpretation of trends.'
)
doc.add_picture('data/output/chart1_annual_average.png', width=Inches(6))
doc.add_paragraph()

# Chart 2
doc.add_heading('Chart 2: Quarterly Average Daily Bookings', 2)
doc.add_paragraph(
    'This time series chart shows quarterly averages for both historical and forecasted data. '
    'The distinction between historical (blue) and forecast (orange) periods is clearly marked, '
    'revealing strong seasonal patterns across quarters.'
)
doc.add_picture('data/output/chart2_quarterly_average.png', width=Inches(6.5))
doc.add_paragraph()

# Chart 3
doc.add_heading('Chart 3: Monthly Average Daily Bookings', 2)
doc.add_paragraph(
    'This chart provides a more granular view of booking patterns by month, comparing historical '
    'and forecasted data. The monthly breakdown reveals clear seasonality with peaks in summer months.'
)
doc.add_picture('data/output/chart3_monthly_average.png', width=Inches(6.5))
doc.add_paragraph()

doc.add_page_break()

# Chart 4
doc.add_heading('Chart 4: Daily Bookings Trend', 2)
doc.add_paragraph(
    'This chart shows the raw daily booking values over the entire time period, including both '
    'historical data and forecasts. The shaded region around the forecast line represents the '
    'confidence interval, indicating the range of uncertainty in the predictions.'
)
doc.add_picture('data/output/chart4_daily_trend.png', width=Inches(6.5))
doc.add_paragraph()

# Chart 5
doc.add_heading('Chart 5: Average Daily Bookings by Day of Week', 2)
doc.add_paragraph(
    'This bar chart analyzes historical booking patterns by day of the week. Weekdays are shown '
    'in blue, while weekend days are in orange, highlighting the difference in booking volumes '
    'between weekdays and weekends.'
)
doc.add_picture('data/output/chart5_day_of_week.png', width=Inches(6))

doc.add_page_break()

# ============================================================================
# ANALYTICAL QUESTIONS SECTION
# ============================================================================
doc.add_heading('Part 2: Analytical Questions', 1)

# Question 1
doc.add_heading('Question 1: Patterns in Short-Term Rental Bookings', 2)
q1_question = doc.add_paragraph()
q1_question.add_run('Question: ').bold = True
q1_question.add_run(
    'Based on the five charts, what general patterns do you observe in the short-term rental '
    'bookings (seasonality, trends, etc.)?'
)

doc.add_heading('Answer:', 3)

doc.add_paragraph(
    'Based on the five charts, the following general patterns are observed in the short-term '
    'rental bookings:'
)

# Pattern 1
p1 = doc.add_paragraph('', style='List Number')
p1.add_run('Strong Seasonal Patterns: ').bold = True
p1.add_run(
    'The monthly and quarterly charts clearly show strong seasonality in booking volumes. '
    'Summer months (June-August, Q3) exhibit significantly higher booking volumes, which is '
    'expected for a beach/vacation destination like Santa Barbara. Winter and early spring '
    'months show lower booking activity, with the lowest volumes typically occurring in '
    'January-February. This seasonal pattern is consistent across all years in the historical '
    'data and is reflected in the forecast as well.'
)

# Pattern 2
p2 = doc.add_paragraph('', style='List Number')
p2.add_run('Weekly Patterns (Weekend Effect): ').bold = True
p2.add_run(
    f'The Day of Week chart reveals a clear weekend effect. Weekends (Saturday and Sunday) '
    f'have noticeably higher average bookings ({day_of_week_avg["Saturday"]:.1f} and '
    f'{day_of_week_avg["Sunday"]:.1f} respectively) compared to weekdays. Friday also shows '
    f'elevated bookings ({day_of_week_avg["Friday"]:.1f}), suggesting people book rentals for '
    f'weekend getaways. Midweek days (Tuesday-Thursday) have the lowest booking volumes, '
    f'averaging around {day_of_week_avg[["Tuesday", "Wednesday", "Thursday"]].mean():.1f} '
    f'bookings per day.'
)

# Pattern 3
p3 = doc.add_paragraph('', style='List Number')
p3.add_run('Overall Trend: ').bold = True
p3.add_run(
    'The daily trend chart shows consistent year-over-year seasonal patterns with predictable '
    'peaks (summer) and troughs (winter). There appears to be some modest growth in booking '
    'volumes from 2021 to 2022. The forecast suggests continuation of seasonal patterns with '
    'expected summer peaks in 2023.'
)

# Pattern 4
p4 = doc.add_paragraph('', style='List Number')
p4.add_run('Volatility and Variability: ').bold = True
p4.add_run(
    'The daily bookings chart shows considerable day-to-day variation, indicating that while '
    'there are clear patterns, individual daily values can fluctuate significantly. The wide '
    'confidence interval in the forecast indicates substantial uncertainty in daily predictions, '
    'though the overall seasonal trend is more predictable.'
)

doc.add_paragraph(
    'In summary, Santa Barbara\'s short-term rental market is highly seasonal, driven by summer '
    'tourism, with weekend demand significantly stronger than weekday demand. The market shows '
    'stable, predictable patterns that can inform revenue management and operational decisions.'
)

doc.add_page_break()

# Question 2
doc.add_heading('Question 2: Annual Trend Discrepancy', 2)
q2_question = doc.add_paragraph()
q2_question.add_run('Question: ').bold = True
q2_question.add_run(
    'Note that we do not have an entire year\'s worth of data for 2021 (starts July) and 2023 '
    '(ends July for history). Explain how the trend in the "Annual Average" chart might be '
    'misleading because of this.'
)

doc.add_heading('Answer:', 3)

doc.add_paragraph(
    'The "Annual Average" chart is highly misleading due to incomplete and unequal data coverage '
    'across the three years. Here\'s why:'
)

# Point 1
p1 = doc.add_paragraph('', style='List Number')
p1.add_run('Incomplete Data Coverage: ').bold = True
p1.add_run(
    f'The dataset contains {len(data_2021)} days of data for 2021 (July 2 - December 31), '
    f'{len(data_2022)} days for 2022 (complete year), and {len(data_2023)} days for 2023 '
    f'(January 1 - July 2). This means 2021 and 2023 each represent only about 50% of a year, '
    f'while 2022 represents a full year. We are not comparing equivalent time periods.'
)

# Point 2
p2 = doc.add_paragraph('', style='List Number')
p2.add_run('Seasonal Bias Creates False Trends: ').bold = True
p2.add_run(
    '2021 appears artificially high because data starts in July, capturing the peak summer season '
    'and high-demand holiday months (November-December), while missing the low-demand winter/spring '
    'months (January-June). Conversely, 2023 appears artificially low because data ends in early '
    'July, capturing primarily winter and spring months while missing the high-demand summer vacation '
    'and holiday periods.'
)

# Point 3
p3 = doc.add_paragraph('', style='List Number')
p3.add_run('The Apparent Decline is an Artifact: ').bold = True
p3.add_run(
    f'The chart shows an apparent declining trend from {annual_avg[2021]:.1f} bookings in 2021 '
    f'to {annual_avg[2022]:.1f} in 2022 to {annual_avg[2023]:.1f} in 2023. However, this is NOT '
    f'a true business decline. It\'s simply the result of comparing summer/fall months (2021) → '
    f'full year (2022) → winter/spring months (2023).'
)

# Point 4
p4 = doc.add_paragraph('', style='List Number')
p4.add_run('Correct Interpretation: ').bold = True
p4.add_run(
    'To properly analyze annual trends, we must either (a) compare only overlapping months across '
    'years, (b) wait for complete calendar years before making annual comparisons, or (c) use '
    'rolling 12-month averages instead of calendar year averages.'
)

conclusion = doc.add_paragraph()
conclusion.add_run('Conclusion: ').bold = True
conclusion.add_run(
    'The Annual Average chart is misleading because it compares different seasonal periods rather '
    'than complete years. What appears to be a business trend is actually just a reflection of '
    'Santa Barbara\'s strong seasonality. Any conclusions about year-over-year performance based '
    'on this chart would be fundamentally flawed.'
)

doc.add_page_break()

# Question 3
doc.add_heading('Question 3: Quarter 3 Discrepancy', 2)
q3_question = doc.add_paragraph()
q3_question.add_run('Question: ').bold = True
q3_question.add_run(
    'Look at the "Quarterly Average" chart. Compare the Historical Q3 data (July-Sept) from '
    'previous years against the Forecasted Q3 data for 2023. Explain why there appears to be a '
    'large discrepancy between them.'
)

doc.add_heading('Answer:', 3)

doc.add_paragraph(
    'The large discrepancy between Historical Q3 2023 and Forecasted Q3 2023 in the Quarterly '
    'Average chart is NOT due to an inaccurate forecast. Rather, it\'s caused by drastically '
    'different data coverage between the two series.'
)

# Point 1
p1 = doc.add_paragraph('', style='List Number')
p1.add_run('The Discrepancy at a Glance: ').bold = True
p1.add_run(
    f'The chart shows Historical Q3 2023 with {q3_2023_hist["Bookings_Historical"].mean():.1f} '
    f'average bookings versus Forecasted Q3 2023 with {q3_2023_forecast["Bookings_Forecast"].mean():.1f} '
    f'average bookings, creating a visual gap that suggests unusual forecast behavior.'
)

# Point 2
p2 = doc.add_paragraph('', style='List Number')
p2.add_run('The Root Cause - Incomplete Historical Data: ').bold = True
p2.add_run(
    f'Historical Q3 2023 contains only {len(q3_2023_hist)} days of data (July 1-2, 2023), '
    f'representing just the first 2 days of the quarter. In contrast, Forecasted Q3 2023 contains '
    f'{len(q3_2023_forecast)} days (July 3 - September 30, 2023), representing the complete quarter. '
    f'We are comparing 2 days of actual data against 92 days of forecasted data!'
)

# Point 3
p3 = doc.add_paragraph('', style='List Number')
p3.add_run('Why the 2-Day Sample is Lower: ').bold = True
p3.add_run(
    'The 2 days of historical data (July 1-2) happen to have lower booking values '
    f'(363 and 378 bookings, averaging {q3_2023_hist["Bookings_Historical"].mean():.1f}). '
    f'These early July days are at the beginning of the peak summer season. Q3 booking volumes '
    f'tend to peak in mid-July through August, so using only 2 days provides no meaningful '
    f'representation of the entire quarter.'
)

# Point 4
p4 = doc.add_paragraph('', style='List Number')
p4.add_run('The Forecast is Actually Consistent with Historical Patterns: ').bold = True
p4.add_run(
    f'When comparing the forecast against complete historical Q3 quarters, we see: 2021 Q3 averaged '
    f'{q3_2021["Bookings_Historical"].mean():.1f} bookings, 2022 Q3 averaged '
    f'{q3_2022["Bookings_Historical"].mean():.1f} bookings, and the 2023 Q3 forecast is '
    f'{q3_2023_forecast["Bookings_Forecast"].mean():.1f} bookings. The forecast is actually quite '
    f'consistent with historical Q3 patterns, not wildly divergent as the chart might suggest.'
)

conclusion = doc.add_paragraph()
conclusion.add_run('Conclusion: ').bold = True
conclusion.add_run(
    'The large discrepancy is entirely explained by comparing 2 days of actual data against 92 days '
    'of forecast data. This is not a meaningful comparison. The forecast itself appears consistent '
    'with historical Q3 patterns, suggesting the model is performing as expected. The chart would be '
    'more accurate if it either excluded the incomplete Historical Q3 2023 data point or added a '
    'visual indicator noting it\'s based on only 2 days.'
)

doc.add_page_break()

# ============================================================================
# CONCLUSION
# ============================================================================
doc.add_heading('Conclusion', 1)

doc.add_paragraph(
    'This analysis of Santa Barbara short-term rental bookings reveals several important insights:'
)

c1 = doc.add_paragraph('The market exhibits strong, predictable seasonal patterns with summer peaks and winter troughs.', style='List Bullet')
c2 = doc.add_paragraph('Weekend demand significantly exceeds weekday demand, suggesting the market is driven by leisure travelers.', style='List Bullet')
c3 = doc.add_paragraph('Data coverage issues can create misleading visualizations and trends, particularly when comparing incomplete time periods.', style='List Bullet')
c4 = doc.add_paragraph('The forecasting model appears to capture historical seasonal patterns appropriately.', style='List Bullet')

doc.add_paragraph()
rec_heading = doc.add_paragraph()
rec_heading.add_run('Recommendations for Future Analysis:').bold = True

r1 = doc.add_paragraph('Use rolling 12-month averages instead of calendar year comparisons to avoid seasonal bias', style='List Bullet')
r2 = doc.add_paragraph('Compare identical time periods across years for accurate year-over-year analysis', style='List Bullet')
r3 = doc.add_paragraph('Clearly label incomplete data periods in all visualizations', style='List Bullet')
r4 = doc.add_paragraph('Consider weekly/monthly granularity for operational decisions given strong day-of-week patterns', style='List Bullet')

# Save the document
output_path = 'data/output/Santa_Barbara_Bookings_Analysis_Report.docx'
doc.save(output_path)

print(f"\n{'=' * 80}")
print("REPORT GENERATION COMPLETE!")
print(f"{'=' * 80}")
print(f"\nWord document saved to: {output_path}")
print("\nGenerated files:")
print("  - Chart 1: data/output/chart1_annual_average.png")
print("  - Chart 2: data/output/chart2_quarterly_average.png")
print("  - Chart 3: data/output/chart3_monthly_average.png")
print("  - Chart 4: data/output/chart4_daily_trend.png")
print("  - Chart 5: data/output/chart5_day_of_week.png")
print(f"  - Word Report: {output_path}")
print("\nYou can now open the Word document in Microsoft Word!")
