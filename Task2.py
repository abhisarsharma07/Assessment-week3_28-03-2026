from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome()
driver.get("https://www.vogue.in/")
driver.maximize_window()
sleep(2)
driver.find_element(By.XPATH, '//a[text()="Shopping"]').click()
sleep(2)
prod = driver.find_element(By.XPATH, '//img[@alt="Image may contain Accessories Adult Person and Headband"]')
driver.execute_script("arguments[0].scrollIntoView();", prod)
sleep(2)
prod.click()
windows = driver.window_handles
driver.switch_to.window(windows[-1])
sleep(2)
name = driver.find_element(By.TAG_NAME, "h1").text
price = driver.find_element(By.XPATH, '//span[@class="money buckscc-money"]').text
print({name: price})
sleep(2)
driver.quit()