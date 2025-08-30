import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager

# 设置字体（如果系统中有'kaiti'字体的话）
plt.rcParams['font.sans-serif'] = ['kaiti']
plt.rcParams["axes.unicode_minus"] = False

# 读取处理后的数据
file_path = "教练场均得分.xlsx"
df = pd.read_excel(file_path)

# 提取数据
coach_names = df['教练姓名']
avg_scores = df['场均得分']
total_matches = df['总执教场次']

# 绘制散点图
plt.figure(figsize=(10, 8))
plt.scatter(total_matches, avg_scores, color='skyblue', alpha=0.7)

# 添加每个教练的名称标签
for i, coach in enumerate(coach_names):
    plt.text(total_matches[i] + 0.5, avg_scores[i], coach, fontsize=9, va='center')

plt.xlabel('总执教场次')
plt.ylabel('场均得分')
plt.title('主教练执教场次与场均得分关系')

plt.grid(True)
plt.tight_layout()

# 保存图片（可选）
plt.savefig('主教练执教场次与场均得分散点图.png')

# 显示图形
plt.show()
