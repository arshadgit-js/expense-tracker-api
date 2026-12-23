import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import dotenv
import os
from sqlalchemy import create_engine
dotenv.load_dotenv()

db_url = os.getenv("DB_URL")
engine =  create_engine(db_url)

df = pd.read_sql_query("""select ct.category, ep.amount, ep.buy_date, ep.item_name 
from expenses as ep 
join categories as ct 
on ct.id = ep.category_id;""", engine)

df["amount"] = df["amount"].astype(float)
df["buy_date"] = pd.to_datetime(df["buy_date"])

category_totals = df.groupby("category")["amount"].sum().sort_values(ascending=False)
monthly_totals = df.groupby(df["buy_date"].dt.to_period("M"))["amount"].sum()
top5 = df.nlargest(5,"amount")[["item_name", "category", "amount", "buy_date"]]

print(df.dtypes)
print(category_totals)
print(monthly_totals)
print(top5)

amounts = df["amount"].to_numpy()
print(f"Mean: {np.mean(amounts)}")
print(f"Standard Deviation: {np.std(amounts)}")

# 1. Sort expenses from highest to lowest for easier comparison
sorted_totals = category_totals.sort_values(ascending=False)

# 2. Set up high-resolution figure
fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)

# 3. Highlight the highest expense in your #8c002a color, mute others in soft gray
colors = ['#8c002a' if val == sorted_totals.max() else '#E2E8F0' for val in sorted_totals.values]
bars = ax.bar(sorted_totals.index, sorted_totals.values, color=colors, width=0.55)

# 4. Add direct currency/amount labels on top of each bar (change ₹ to $ if needed)
ax.bar_label(bars, fmt='₹{:,.0f}', padding=5, fontsize=10, fontweight='bold', color='#1E293B')

# 5. Clean up borders (spines) and redundant y-axis labels
ax.spines[['top', 'right', 'left']].set_visible(False)
ax.spines['bottom'].set_color('#CBD5E1')
ax.tick_params(bottom=False, left=False, labelleft=False, labelsize=10, colors='#334155')

# 6. Give breathing room at the top so the tallest label never touches the title
ax.set_ylim(0, sorted_totals.max() * 1.15)

# 7. Left-aligned title and subtitle
ax.set_title("Total Expenses by Category", loc='left', fontsize=14, fontweight='bold', pad=22, color='#0F172A')
ax.text(0, 1.03, "Sorted from highest to lowest spending", transform=ax.transAxes, fontsize=10, color='#64748B')

plt.tight_layout()


# 1. Prepare data labels as strings
months = monthly_totals.index.astype(str)
amounts = monthly_totals.values

# 2. Set up high-resolution figure matching your bar chart
fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)

# 3. Plot smooth line with crisp white-outlined markers
ax.plot(
    months, amounts,
    color='#8c002a',
    linewidth=2.5,
    marker='o',
    markersize=7,
    markerfacecolor='#8c002a',
    markeredgecolor='white',
    markeredgewidth=1.5,
    zorder=3
)

# 4. Add a subtle translucent crimson fill under the line
ax.fill_between(months, amounts, color='#8c002a', alpha=0.08, zorder=2)

# 5. Annotate each data point directly above the marker
y_offset = (amounts.max() - amounts.min()) * 0.05 if len(amounts) > 1 else amounts.max() * 0.03
for x, y in zip(months, amounts):
    ax.text(
        x, y + y_offset,
        f'₹{y:,.0f}',
        ha='center', va='bottom',
        fontsize=9, fontweight='bold', color='#1E293B'
    )

# 6. Clean up borders and add faint horizontal gridlines
ax.spines[['top', 'right', 'left']].set_visible(False)
ax.spines['bottom'].set_color('#CBD5E1')
ax.yaxis.grid(True, linestyle='--', linewidth=0.8, color='#E2E8F0', zorder=1)
ax.tick_params(bottom=False, left=False, labelleft=False, labelsize=10, colors='#334155')

# 7. Add top & bottom breathing room so labels never clip
ax.set_ylim(min(0, amounts.min() * 0.9), amounts.max() * 1.18)

# 8. Left-aligned title and subtitle
ax.set_title("Monthly Expense Trend", loc='left', fontsize=14, fontweight='bold', pad=22, color='#0F172A')
ax.text(0, 1.03, "Total monthly spending (₹)", transform=ax.transAxes, fontsize=10, color='#64748B')

plt.tight_layout()
plt.show()
