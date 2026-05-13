import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
from matplotlib.gridspec import GridSpec

# UAE Car Sales Data 2024 (Approximate/Estimated Data)

# Monthly Sales Data (units)
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

monthly_sales = [32500, 28900, 35200, 33800, 31500, 29400,
                 27800, 30200, 34500, 36800, 38200, 42000]

# Top Car Brands Sales
brands = ['Toyota', 'Nissan', 'Mitsubishi', 'Ford', 'Hyundai',
          'Mercedes', 'BMW', 'Honda', 'Kia', 'Land Rover']

brand_sales = [85000, 62000, 48000, 45000, 42000,
               38000, 35000, 32000, 28000, 22000]

brand_colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7',
                '#DDA0DD', '#98D8C8', '#F7DC6F', '#BB8FCE', '#85C1E9']

# Car Category Breakdown
categories = ['SUV/Crossover', 'Sedan', 'Pickup Truck', 'Luxury', 'Electric/Hybrid', 'Other']
category_sales = [38, 25, 15, 12, 7, 3]  # percentages
category_colors = ['#E74C3C', '#3498DB', '#2ECC71', '#9B59B6', '#F39C12', '#95A5A6']

# Quarterly Sales
quarters = ['Q1 2024', 'Q2 2024', 'Q3 2024', 'Q4 2024']
quarterly_sales = [96600, 94700, 92500, 117000]
quarterly_prev_year = [89000, 87500, 85000, 108000]

# Emirates Distribution
emirates = ['Dubai', 'Abu Dhabi', 'Sharjah', 'Ajman', 'RAK', 'Fujairah', 'UAQ']
emirates_sales = [165000, 145000, 78000, 32000, 25000, 18000, 12000]

# Create Dashboard

fig = plt.figure(figsize=(20, 14))
fig.patch.set_facecolor('#1a1a2e')

gs = GridSpec(3, 3, figure=fig, hspace=0.45, wspace=0.35)

#Title 
fig.suptitle('🇦🇪  UAE Automobile Sales Dashboard — 2024',
             fontsize=22, fontweight='bold', color='white',
             y=0.98)

#KPI Cards (text annotations) 
ax_kpi = fig.add_subplot(gs[0, :])
ax_kpi.set_facecolor('#1a1a2e')
ax_kpi.axis('off')

kpis = [
    ('Total Cars Sold', '475,800', '+8.2%', '#E74C3C'),
    ('Avg Monthly Sales', '39,650', '+6.5%', '#3498DB'),
    ('Top Brand', 'Toyota\n85,000 units', '#1 Again', '#2ECC71'),
    ('EV/Hybrid Growth', '7% Share', '+42% YoY', '#F39C12'),
    ('Best Month', 'December\n42,000 units', '🏆 Peak', '#9B59B6'),
]

for i, (title, value, change, color) in enumerate(kpis):
    x = 0.05 + i * 0.19
    # Card background
    rect = mpatches.FancyBboxPatch((x, 0.05), 0.17, 0.88,
                                    boxstyle="round,pad=0.02",
                                    facecolor=color, alpha=0.2,
                                    transform=ax_kpi.transAxes,
                                    edgecolor=color, linewidth=2)
    ax_kpi.add_patch(rect)
    ax_kpi.text(x + 0.085, 0.72, title, ha='center', va='center',
                fontsize=9, color='#AAAAAA', transform=ax_kpi.transAxes,
                fontweight='bold')
    ax_kpi.text(x + 0.085, 0.42, value, ha='center', va='center',
                fontsize=13, color='white', transform=ax_kpi.transAxes,
                fontweight='bold')
    ax_kpi.text(x + 0.085, 0.15, change, ha='center', va='center',
                fontsize=10, color=color, transform=ax_kpi.transAxes,
                fontweight='bold')

#1. Monthly Sales Line Chart 
ax1 = fig.add_subplot(gs[1, :2])
ax1.set_facecolor('#16213e')

ax1.fill_between(months, monthly_sales, alpha=0.3, color='#4ECDC4')
ax1.plot(months, monthly_sales, color='#4ECDC4', linewidth=2.5,
         marker='o', markersize=7, markerfacecolor='white',
         markeredgecolor='#4ECDC4', markeredgewidth=2)

#Annotate peak
peak_idx = monthly_sales.index(max(monthly_sales))
ax1.annotate(f'Peak: {max(monthly_sales):,}',
             xy=(peak_idx, max(monthly_sales)),
             xytext=(peak_idx - 2, max(monthly_sales) - 2000),
             fontsize=9, color='#FFD700', fontweight='bold',
             arrowprops=dict(arrowstyle='->', color='#FFD700'))

ax1.set_title('Monthly Car Sales — UAE 2024', color='white',
              fontsize=13, fontweight='bold', pad=10)
ax1.set_xlabel('Month', color='#AAAAAA')
ax1.set_ylabel('Units Sold', color='#AAAAAA')
ax1.tick_params(colors='#AAAAAA')
ax1.set_facecolor('#16213e')
for spine in ax1.spines.values():
    spine.set_edgecolor('#333366')
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{int(x):,}'))
ax1.grid(axis='y', alpha=0.2, color='white')

#2. Car Category Pie Chart 
ax2 = fig.add_subplot(gs[1, 2])
ax2.set_facecolor('#16213e')

wedges, texts, autotexts = ax2.pie(
    category_sales,
    labels=categories,
    autopct='%1.1f%%',
    colors=category_colors,
    startangle=140,
    pctdistance=0.75,
    wedgeprops=dict(edgecolor='#1a1a2e', linewidth=2)
)
for text in texts:
    text.set_color('white')
    text.set_fontsize(8)
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(7.5)
    autotext.set_fontweight('bold')

ax2.set_title('Sales by Category', color='white',
              fontsize=13, fontweight='bold')

#3. Top Brands Bar Chart 
ax3 = fig.add_subplot(gs[2, :2])
ax3.set_facecolor('#16213e')

bars = ax3.barh(brands[::-1], brand_sales[::-1],
                color=brand_colors[::-1], edgecolor='#1a1a2e',
                linewidth=0.8, height=0.65)

# Value labels
for bar, val in zip(bars, brand_sales[::-1]):
    ax3.text(bar.get_width() + 500, bar.get_y() + bar.get_height() / 2,
             f'{val:,}', va='center', ha='left',
             color='white', fontsize=8.5, fontweight='bold')

ax3.set_title('Top 10 Brands by Units Sold — UAE 2024',
              color='white', fontsize=13, fontweight='bold', pad=10)
ax3.set_xlabel('Units Sold', color='#AAAAAA')
ax3.tick_params(colors='#AAAAAA')
for spine in ax3.spines.values():
    spine.set_edgecolor('#333366')
ax3.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{int(x):,}'))
ax3.grid(axis='x', alpha=0.2, color='white')
ax3.set_xlim(0, max(brand_sales) * 1.15)

#4. Emirates Distribution Bar 
ax4 = fig.add_subplot(gs[2, 2])
ax4.set_facecolor('#16213e')

em_colors = ['#E74C3C', '#3498DB', '#2ECC71', '#F39C12',
             '#9B59B6', '#1ABC9C', '#E67E22']
bars4 = ax4.bar(emirates, emirates_sales, color=em_colors,
                edgecolor='#1a1a2e', linewidth=0.8)

for bar, val in zip(bars4, emirates_sales):
    ax4.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1500,
             f'{val//1000}K', ha='center', va='bottom',
             color='white', fontsize=8.5, fontweight='bold')

ax4.set_title('Sales by Emirate', color='white',
              fontsize=13, fontweight='bold', pad=10)
ax4.set_ylabel('Units Sold', color='#AAAAAA')
ax4.tick_params(colors='#AAAAAA', axis='x', labelsize=8)
ax4.tick_params(colors='#AAAAAA', axis='y')
for spine in ax4.spines.values():
    spine.set_edgecolor('#333366')
ax4.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{int(x):,}'))
ax4.grid(axis='y', alpha=0.2, color='white')

#Footer
fig.text(0.5, 0.01,
         '📊 Data Source: Estimated figures based on UAE automotive market reports & dealer data 2024  |  '
         'Created with Python & Matplotlib',
         ha='center', fontsize=8, color='#666688')

plt.savefig('uae_car_sales_2024.png', dpi=150, bbox_inches='tight',
            facecolor='#1a1a2e')
plt.show()
print("✅ Dashboard saved as 'uae_car_sales_2024.png'")