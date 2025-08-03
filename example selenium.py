from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time

# 🟡 Replace with your correct path
driver_path = r"C:\Users\jeevi\Downloads\edgedriver_win64\msedgedriver.exe"

# Launch Edge browser
service = Service(executable_path=driver_path)
driver = webdriver.Edge(service=service)

driver.get("https://www.google.com")
time.sleep(2)

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium with Python")
search_box.submit()

time.sleep(1)
driver.save_screenshot(r"C:\Users\jeevi\Downloads\search_result.png")

driver.quit()
