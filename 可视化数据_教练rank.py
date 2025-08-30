import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import font_manager

# 设置字体，确保中文正常显示
plt.rcParams['font.sans-serif'] = ['kaiti']
plt.rcParams['axes.unicode_minus'] = False

# 读取Excel文件
df = pd.read_excel('教练rank.xlsx')

# 确保列名正确
df.columns = ['教练姓名', 'Final rank', 'Best rank', 'Worst rank']

# 过滤掉那些在任何一列中没有有效rank值的教练
df = df.dropna(subset=['Final rank', 'Best rank', 'Worst rank'])

# 准备数据以便在柱状图中展示
coach_names = df['教练姓名'].unique()
n_coaches = len(coach_names)
index_final = range(0, 3 * n_coaches, 3)  # 控制教练之间的间隔
index_best = [x + 0.5 for x in index_final]  # 稍微偏移以便并排显示
index_worst = [x + 1 for x in index_final]  # 再次偏移

# 提取每个教练的rank值
final_ranks = df['Final rank'].tolist()
best_ranks = df['Best rank'].tolist()
worst_ranks = df['Worst rank'].tolist()

# 绘制柱状图
fig, ax = plt.subplots(figsize=(10, 6))

# 第一个柱状图（Final rank）
rects1 = ax.bar(index_final, final_ranks, label='Final rank', color='C0', width=0.5)

# 第二个柱状图（Best rank），并排显示
rects2 = ax.bar(index_best, best_ranks, label='Best rank', color='C1', width=0.5)

# 第三个柱状图（Worst rank），并排显示
rects3 = ax.bar(index_worst, worst_ranks, label='Worst rank', color='C2', width=0.5)

# 添加标题和标签
ax.set_title('教练排名')
ax.set_xlabel('教练姓名')
ax.set_ylabel('排名')
ax.set_xticks(index_final)
ax.set_xticklabels(coach_names, rotation=45)
ax.legend()

# 添加图例（如果需要的话）
ax.legend(loc='upper right')

# 显示图形
plt.tight_layout()
plt.savefig('教练rank柱状图.png')  # 保存为PNG文件
plt.show()