from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
import pandas as pd
import time
import random
import os

# 目标URL
url = 'https://www.thecfa.cn/src/CoachPlayers/CoachPlayers.html?rankingGoal=1'

# 使用 Edge 浏览器 (需要安装 Microsoft WebDriver)
driver = webdriver.Edge()
driver.maximize_window()

def random_wait(min_time=2, max_time=5):
    time.sleep(random.uniform(min_time, max_time))

try:
    driver.get(url)
    random_wait()

    # 点击"主教练"按钮
    try:
        coach_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'coachAndPlayer')]/div[contains(@class, 'coach')]"))
        )
        ActionChains(driver).move_to_element(coach_button).click().perform()
        print("已点击'主教练'按钮")
    except TimeoutException:
        print("未能找到或点击'主教练'按钮")
        driver.quit()
        exit()

    random_wait(5, 8)

    all_data = []
    page = 1

    while True:
        # 等待表格加载
        try:
            WebDriverWait(driver, 20).until(
                EC.presence_of_element_located((By.ID, 'coachList'))
            )
        except TimeoutException:
            print("表格加载超时")
            break

        # 获取表格数据
        table = driver.find_element(By.ID, 'coachList')
        rows = table.find_elements(By.TAG_NAME, 'tr')

        for row in rows:
            cells = row.find_elements(By.TAG_NAME, 'td')
            if cells:
                row_data = [cell.text.strip() for cell in cells]
                all_data.append(row_data)

        print(f"已处理第 {page} 页")

        # 尝试找到并点击"下一页"按钮
        try:
            # 使用 JavaScript 获取所有分页按钮
            pagination_buttons = driver.execute_script(
                "return document.querySelectorAll('.pagination_page')"
            )
            next_button = None
            for button in pagination_buttons:
                if button.text.strip() == '下一页':
                    next_button = button
                    break

            if next_button and 'disabled' not in next_button.get_attribute('class'):
                print("尝试点击'下一页'按钮")
                driver.execute_script("arguments[0].scrollIntoView(true);", next_button)
                driver.execute_script("arguments[0].click();", next_button)
                page += 1
                random_wait(3, 6)
            else:
                print("未找到可用的'下一页'按钮，可能已到达最后一页")
                break
        except Exception as e:
            print(f"点击'下一页'按钮时出错: {e}")
            break

    columns = ["教练姓名", "出生日期", "执教起止时间", "执教场次", "胜场次",
               "平场次", "负场次", "执教胜率", "进球", "失球",
               "净胜球", "黄牌", "红牌"]
    df = pd.DataFrame(all_data, columns=columns)

    # 尝试保存文件，如果失败则使用时间戳创建唯一文件名
    try:
        df.to_excel("主教练信息.xlsx", index=False)
        print("数据已保存到 '主教练信息.xlsx'")
    except PermissionError:
        timestamp = int(time.time())
        filename = f"主教练信息.xlsx"
        df.to_excel(filename, index=False)
        print(f"数据已保存到 '{filename}'")

    print(f"共处理 {page} 页")

except Exception as e:
    print(f"发生错误: {e}")

finally:
    driver.quit()