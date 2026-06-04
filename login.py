# 导入系统相关模块，用于获取命令行参数
import sys
# 导入时间模块，用于程序等待/延迟
from time import sleep

# 导入Selenium浏览器自动化核心库
from selenium import webdriver
# 导入鼠标操作模块（移动、点击、输入等）
from selenium.webdriver import ActionChains
# 导入元素定位方式（通过标签、ID、类名等定位）
from selenium.webdriver.common.by import By
# 导入显式等待工具，等待页面元素加载
from selenium.webdriver.support.ui import WebDriverWait
# 导入等待条件（判断元素是否存在、是否可点击等）
from selenium.webdriver.support import expected_conditions as EC

# 计算要登录的账号数量：命令行参数总个数 ÷ 2（前半是邮箱，后半是密码）
acccounts = int(len(sys.argv[1:])/2)
# 打印配置的账号总数
print(f'Config {acccounts} accounts')

# 循环遍历每一个账号，依次登录
for i in range(acccounts):
    # 获取当前循环账号的邮箱：从参数第1位开始取，依次取邮箱
    email = sys.argv[1+i]
    # 获取当前循环账号的密码：从参数 1+账号数 位置开始取密码
    passwd = sys.argv[1+i+acccounts]
    # 打印分割线
    print('----------------------------')

    # ====================== 1. 启动浏览器并配置参数 ======================
    # 创建Chrome浏览器配置对象
    options = webdriver.ChromeOptions()
    # 启用无头模式（后台运行，不显示浏览器窗口）
    options.add_argument("--headless=new")
    # 隐藏浏览器的自动化控制特征，避免被网站检测
    options.add_argument("--disable-blink-features=AutomationControlled")
    # 关闭沙盒模式（Linux/服务器环境必需）
    options.add_argument("--no-sandbox")
    # 关闭共享内存使用，避免浏览器崩溃
    options.add_argument("--disable-dev-shm-usage")
    # 设置浏览器窗口大小（固定分辨率，保证点击坐标准确）
    options.add_argument("--window-size=1280,800")
    # 关闭浏览器的“自动化控制”提示条
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    # 禁用自动化扩展程序
    options.add_experimental_option('useAutomationExtension', False)

    # 启动Chrome浏览器，应用上面的配置
    driver = webdriver.Chrome(options=options)
    # 打开雀魂游戏官网
    driver.get("https://game.maj-soul.net/1/")
    # 打印当前账号加载提示
    print(f'Account {i+1} loading game...')

    # ====================== 等待游戏页面加载完成 ======================
    try:
        # 最多等待60秒，直到页面中的canvas元素（游戏画布）加载出来
        screen = WebDriverWait(driver, 60).until(
            EC.presence_of_element_located((By.TAG_NAME, "canvas"))
        )
    # 如果超时没加载出来，就关闭浏览器并抛出异常
    except:
        driver.quit()
        raise

    # 等待60秒，游戏资源、登录弹窗完整渲染
    sleep(60)

    # ====================== 2. 输入邮箱 ======================
    # 鼠标移动到游戏画布的指定坐标，点击激活输入框
    ActionChains(driver)\
        .move_to_element_with_offset(screen, 350, -135)\
        .click()\
        .perform()
    # 等待2秒，确保输入框已激活
    sleep(2)
    # 输入当前账号的邮箱地址
    ActionChains(driver)\
        .send_keys(email)\
        .perform()
    # 等待2秒，输入完成
    sleep(2)

    # ====================== 3. 输入密码 ======================
    # 鼠标移动到密码框坐标，点击激活
    ActionChains(driver)\
        .move_to_element_with_offset(screen, 350, -50)\
        .click()\
        .perform()
    # 等待2秒
    sleep(2)
    # 输入当前账号的密码
    ActionChains(driver)\
        .send_keys(passwd)\
        .perform()
    # 等待2秒
    sleep(2)

    # ====================== 4. 点击登录按钮 ======================
    # 鼠标移动到登录按钮坐标，点击登录
    ActionChains(driver)\
        .move_to_element_with_offset(screen, 350, 60)\
        .click()\
        .perform()
    # 打印登录提示
    print(f'Account {i+1} entering game...')
    # 【修改处：登录进主界面等待由20s改为120s，加长加载等待】
    sleep(120)
    # 打印当前账号登录完成
    print(f'Account {i+1} login completed')

    # 关闭当前浏览器，继续循环下一个账号
    driver.quit()
