from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import pandas as pd

url='https://inside.fifa.com/fifa-world-ranking/CHN?gender=men'

browser = webdriver.Edge()
browser.maximize_window()
browser.get(url)
browser.implicitly_wait(10)


# 找到所有符合条件的按钮元素
buttons = browser.find_elements(By.XPATH, "//div[@class='button-module_contentContainer__QyE5V' and text()='Show full rankings']")
some_buttons = buttons[0]
# 如果找到了符合条件的按钮，则点击第一个按钮
if buttons:
    browser.execute_script("arguments[0].click();", some_buttons)
    print("Clicked on 'Show full rankings' button.")
else:
    print("No 'Show full rankings' button found.")

table_elements = browser.find_elements(By.XPATH, "//section[@class='historic-ranking-table_tableWrapper__pFG_t']//td")
data = [element.text.strip() for element in table_elements]
num_cols = 6
num_rows = math.ceil(len(data) / num_cols)
formatted_data = []

for i in range(num_rows):
    start_index = i * num_cols
    end_index = min((i + 1) * num_cols, len(data))
    row_data = data[start_index:end_index]
    formatted_data.append(row_data)

# 关闭浏览器
browser.quit()

# 将数据存入DataFrame
df = pd.DataFrame(formatted_data, columns=['Year', 'Final rank', 'Best rank', 'Worst rank', 'Biggest climb', 'Biggest fall'])

# 将DataFrame保存到Excel文件
excel_file = 'FIFA.xlsx'
df.to_excel(excel_file, index=False)

print(f"数据已成功保存到 {excel_file}")