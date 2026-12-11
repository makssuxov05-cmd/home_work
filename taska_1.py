from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import  Options
from time import sleep

options = Options()
# options.add_argument('start-maximized')
options.add_argument('--window-size=500,1080')
driver = webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.set_window_size(500,1080)
driver.get('https://www.google.com/')
search_input = driver.find_element(By.NAME, 'q')
search_input.send_keys('cat')
sleep(10)
