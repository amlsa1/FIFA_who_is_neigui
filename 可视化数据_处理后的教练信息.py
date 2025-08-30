import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager

# 设置字体（如果系统中有'kaiti'字体的话）
plt.rcParams['font.sans-serif'] = ['kaiti']
plt.rcParams["axes.unicode_minus"] = False

# 读取处理后的数据
file_path = "教练场均得分.xlsx"
df = pd.read_excel(file_path)

# 按场均得分排序
df = df.sort_values(by='场均得分', ascending=False)

# 绘制柱状图
plt.figure(figsize=(10, 8))
bar_heights = df['场均得分']
bars = plt.barh(df['教练姓名'], bar_heights, color='skyblue')


plt.xlabel('场均得分')
plt.ylabel('教练姓名')
plt.title('教练场均得分柱状图')

plt.gca().invert_yaxis()  # 反转y轴，使得得分高的教练显示在上方
plt.tight_layout()

# 保存图片（可选）
plt.savefig('教练平均得分柱状图.png')

# 显示图形
plt.show()