import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import pyplot as plt
from matplotlib import font_manager

fontnamelist = font_manager.get_font_names()
print(fontnamelist)

plt.rcParams['font.sans-serif']=['kaiti']

plt.rcParams["axes.unicode_minus"]=False #解决图像中的"-"负号的乱码问题

# 读取数据
df = pd.read_excel("主教练信息.xlsx")

# 修改列名称为英文
df.columns = ["Coach Name", "Date of Birth", "Coaching Period", "Matches Coached", "Wins",
              "Draws", "Losses", "Winning Percentage", "Goals Scored", "Goals Conceded",
              "Goal Difference", "Yellow Cards", "Red Cards"]

# 处理数据：转换胜率列为数值类型
df['Winning Percentage'] = df['Winning Percentage'].str.rstrip('%').astype(float) / 100.0

# 以教练姓名为x轴，胜率为y轴，绘制柱状图
plt.figure(figsize=(12, 8))
plt.barh(df['Coach Name'], df['Winning Percentage'], color='blue', alpha=0.6)

plt.xlabel('Winning Percentage')
plt.ylabel('Coach Name')
plt.title('Coaching Winning Percentage by Coach')
plt.grid(True)
plt.tight_layout()



# 保存图像或显示图像
plt.savefig('教练胜率柱状图.png')  # 保存为PNG文件
plt.show()  # 显示图像
