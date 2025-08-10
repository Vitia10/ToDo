from selenium import webdriver
from selenium.webdriver.common.by import By
browser = webdriver.Firefox()
browser.get('http://127.0.0.1:8000/')
# browser.find_elements(By.TAG_NAME,'h1')
assert 'Home' in browser.title
print('OK')
browser.quit()