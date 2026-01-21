from time import sleep

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time



option = Options()
option.add_experimental_option('detach', True)


chrome_browser = webdriver.Chrome(options=option)

chrome_browser.maximize_window()

chrome_browser.get("https://www.saucedemo.com/")

#Using ID Locator

userName=chrome_browser.find_element(By.XPATH,"//input[@id='user-name']")
userName.send_keys("standard_user")
passWord=chrome_browser.find_element(By.XPATH,"//input[@id='password']")
passWord.send_keys("secret_sauce")
#Wait Time
time.sleep(3)

login_button=chrome_browser.find_element(By.XPATH,"//input[@id='login-button']")
login_button.click()

product_select=chrome_browser.find_element(By.XPATH,"//a[@id='item_1_title_link']")
product_select.click()

#Wait Time
time.sleep(3)

add_cart=chrome_browser.find_element(By.XPATH,"//button[@id='add-to-cart']")
add_cart.click()

#Wait Time
time.sleep(3)
back_to_product=chrome_browser.find_element(By.XPATH,"//button[@id='back-to-products']")
back_to_product.click()

time.sleep(3)

product_select1=chrome_browser.find_element(By.XPATH,"//a[@id='item_3_title_link']")
product_select1.click()

time.sleep(3)

add_cart=chrome_browser.find_element(By.XPATH,"//button[@id='add-to-cart']")
add_cart.click()

time.sleep(3)

chrome_browser.find_element(By.XPATH,"//a[@class='shopping_cart_link']").click()
chrome_browser.find_element(By.XPATH,"//button[@id='checkout']").click()
#Wait Time
time.sleep(3)

first_name=chrome_browser.find_element(By.XPATH,"//input[@id='first-name']")
first_name.send_keys("Balaji")
#Wait Time
time.sleep(3)

Last_name=chrome_browser.find_element(By.XPATH,"//input[@id='last-name']")
Last_name.send_keys("KD")
#Wait Time
time.sleep(3)

Post_code=chrome_browser.find_element(By.XPATH,"//input[@id='postal-code']")
Post_code.send_keys("123456")
#Wait Time
time.sleep(3)

chrome_browser.find_element(By.XPATH,"//input[@id='continue']").click()
#Wait Time
time.sleep(3)

chrome_browser.find_element(By.XPATH,"//button[@id='finish']").click()
#Wait Time
time.sleep(3)

message=chrome_browser.find_element(By.XPATH,"//h2[text()='Thank you for your order!']")
print(message.text)

#Wait Time
time.sleep(3)

menu_button=chrome_browser.find_element(By.XPATH,"//button[@id='react-burger-menu-btn']")
menu_button.click()

#Wait Time
time.sleep(3)

chrome_browser.find_element(By.XPATH,"//a[@id='logout_sidebar_link']").click()

