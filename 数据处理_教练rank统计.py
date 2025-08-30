import pandas as pd
from datetime import datetime
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Cursor

# 加载数据
fifa_df = pd.read_excel('FIFA.xlsx',na_values=['-'])
coach_df = pd.read_excel('主教练信息.xlsx')

# 解析起止时间
def parse_duration(duration):
    # 清理字符串，去除可能的空格
    duration = duration.strip()
    start, _, end_or_none = duration.partition('至')
    if '至今' in end_or_none:
        end = datetime.now().strftime('%Y-%m-%d')  # 假设当前时间作为结束时间
    else:
        end = end_or_none.strip()  # 清理结束日期字符串
    try:
        return pd.to_datetime(start), pd.to_datetime(end)
    except ValueError as e:
        print(f"Error parsing date for duration '{duration}': {e}")
        return None, None  # 如果解析失败，返回None

# 假设'执教起止时间'是包含起止时间的列名
try:
    coach_df[['Start', 'End']] = pd.DataFrame(coach_df['执教起止时间'].apply(parse_duration).tolist(), index=coach_df.index)
    coach_df.drop(columns=['执教起止时间'], inplace=True)  # 删除原始'执教起止时间'列
except KeyError:
    print("Column '执教起止时间' not found in the coach dataframe.")

# 提取每个主教练执教时间内的最低排名
result_dict = {}
for index, row in coach_df.iterrows():
    name = row['教练姓名']
    start, end = row['Start'], row['End']
    # 筛选FIFA数据中的时间段
    filtered_fifa = fifa_df[(fifa_df['Year'] >= start.year) & (fifa_df['Year'] <= end.year)]
    # 提取最低排名（如果有多个相同年份，取最低值）
    min_final_rank = filtered_fifa['Final rank'].replace('-', np.nan).min()
    min_best_rank = filtered_fifa['Best rank'].replace('-', np.nan).min()
    min_worst_rank = filtered_fifa['Worst rank'].replace('-', np.nan).min()
    # 保存到结果字典中
    if name not in result_dict:
        result_dict[name] = {'Final rank': min_final_rank, 'Best rank': min_best_rank, 'Worst rank': min_worst_rank}

    # 将结果字典转换为DataFrame
result_df = pd.DataFrame(result_dict).T.reset_index().rename(columns={'index': '教练姓名'})

# 保存到新的Excel文件
result_df.to_excel('教练rank.xlsx', index=False)