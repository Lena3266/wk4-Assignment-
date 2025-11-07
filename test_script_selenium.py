from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

# Test Valid Login
driver.get("https://example.com/login")
driver.find_element(By.ID, "username").send_keys("correct_user")
driver.find_element(By.ID, "password").send_keys("correct_pass")
driver.find_element(By.ID, "login-btn").click()
time.sleep(2)
valid_login_success = "Dashboard" in driver.page_source

# Test Invalid Login
driver.get("https://example.com/login")
driver.find_element(By.ID, "username").send_keys("wrong_user")
driver.find_element(By.ID, "password").send_keys("wrong_pass")
driver.find_element(By.ID, "login-btn").click()
time.sleep(2)
invalid_login_success = "Invalid credentials" in driver.page_source

driver.quit()

print("Valid Login Test:", "PASSED" if valid_login_success else "FAILED")
print("Invalid Login Test:", "PASSED" if invalid_login_success else "FAILED")

