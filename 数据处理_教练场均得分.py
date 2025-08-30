import pandas as pd

# 读取 Excel 文件
file_path = "主教练信息.xlsx"
df = pd.read_excel(file_path)

# 计算每位教练的场均得分和执教场次
coach_data = {}
for index, row in df.iterrows():
    coach_name = row["教练姓名"]
    win = int(row["胜场次"])
    draw = int(row["平场次"])
    loss = int(row["负场次"])
    matches = win + draw + loss

    if matches > 3:
        score = (win * 3 + draw * 1 + loss * 0) / matches
        if coach_name in coach_data:
            coach_data[coach_name]["得分"].append(score)
            coach_data[coach_name]["执教场次"].append(matches)
        else:
            coach_data[coach_name] = {"得分": [score], "执教场次": [matches]}

# 计算每位教练的平均场均得分
avg_scores = {}
for coach, data in coach_data.items():
    avg_score = sum(data["得分"]) / len(data["得分"])
    total_matches = sum(data["执教场次"])
    avg_scores[coach] = {"场均得分": avg_score, "总执教场次": total_matches}

# 移除场均得分为0的教练
avg_scores = {coach: score_data for coach, score_data in avg_scores.items() if score_data["场均得分"] > 0}

# 转换成DataFrame
processed_df = pd.DataFrame(avg_scores.values(), index=avg_scores.keys())
processed_df.index.name = '教练姓名'
processed_df.reset_index(inplace=True)
processed_df = processed_df[['教练姓名', '场均得分', '总执教场次']]

# 将处理后的数据保存到新的 Excel 文件
processed_df.to_excel("教练场均得分.xlsx", index=False)

print("数据处理完成")
