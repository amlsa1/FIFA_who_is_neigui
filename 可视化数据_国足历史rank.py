import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Cursor



# 读取Excel文件
df = pd.read_excel('FIFA.xlsx')

# 提取数据并处理空数据
years = df['Year']

best_ranks = df['Best rank'].replace('-', np.nan).astype(float)  # 将'-'替换为NaN，并转换为浮点数
worst_ranks = df['Worst rank'].replace('-', np.nan).astype(float)  # 将'-'替换为NaN，并转换为浮点数
final_ranks = df['Final rank'].replace('-', np.nan).astype(float)  # 提取 Final rank 列，将'-'替换为NaN，并转换为浮点数

# 创建折线图
fig, ax = plt.subplots(figsize=(10, 6))  # 设置图形大小，可根据需要调整

# 绘制 Best rank 折线图
ax.plot(years, best_ranks, marker='o', linestyle='-', color='g', label='Best Rank')

# 绘制 Worst rank 折线图
ax.plot(years, worst_ranks, marker='s', linestyle='--', color='r', label='Worst Rank')

# 绘制 Final rank 折线图
ax.plot(years, final_ranks, marker='^', linestyle='-', color='b', label='Final Rank')

# 添加标题和标签
ax.set_title('Rank Over Years')
ax.set_xlabel('Year')
ax.set_ylabel('Rank')

# 添加网格线
ax.grid(True)

# 添加图例
ax.legend()

# 鼠标悬停时显示数据
cursor = Cursor(ax, useblit=True, color='red', linewidth=1)  # 使用 Cursor 处理器
annot = ax.annotate('', xy=(0, 0), xytext=(-20, 20), textcoords='offset points',
                    bbox=dict(boxstyle='round,pad=0.5', fc='yellow', alpha=0.5),
                    arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'))

annot.set_visible(False)

def hover(event):
    vis = annot.get_visible()
    if event.inaxes == ax:
        for i in range(len(years)):
            contains, _ = ax.lines[0].contains(event)
            if contains:
                x = years[i]
                best_rank = best_ranks[i] if pd.notna(best_ranks[i]) else 'N/A'
                worst_rank = worst_ranks[i] if pd.notna(worst_ranks[i]) else 'N/A'
                final_rank = final_ranks[i] if pd.notna(final_ranks[i]) else 'N/A'
                text = f'Year: {x}\nBest Rank: {best_rank}\nWorst Rank: {worst_rank}\nFinal Rank: {final_rank}'
                annot.xy = (x, event.ydata)
                annot.set_text(text)
                annot.set_visible(True)
                fig.canvas.draw_idle()
                return
    if vis:
        annot.set_visible(False)
        fig.canvas.draw_idle()

fig.canvas.mpl_connect('motion_notify_event', hover)

plt.tight_layout()  # 自动调整布局，防止文字叠加
plt.savefig('国足FIFA历史rank.png')
plt.show()
