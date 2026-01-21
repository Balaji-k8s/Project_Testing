import time

from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

#For browser open until manual close

chrome_options = Options()
chrome_options.add_experimental_option("detach", True )
#chrome_options.add_argument("--incognito")
chrome_options.add_argument("--disable-extensions")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
prefs={ "autofill.profile_enable": False,
        "autofill.address_enable": False,
         "credentials_enable_service": False,
         "profile.password_manager_enable": False,
         "autofill.credit_card_enable": False,
        "profile.default_content_setting_values.notifications":2}

chrome_options.add_experimental_option("prefs",prefs)

#Browser Launch
driver = webdriver.Chrome(options=chrome_options)

#Browser Maximize
driver.maximize_window()
driver.implicitly_wait(30)

#Browser sleep time
time.sleep(3)

#load the url
driver.get("https://demowebshop.tricentis.com/")

#Browser sleep time
time.sleep(3)

#finding Login button
login_button= driver.find_element(By.XPATH,"//a[text()='Log in']")
login_button.click()

#Browser sleep time
time.sleep(3)

#login_detail
User_Email=driver.find_element(By.XPATH,"//input[@id='Email']")
User_Email.send_keys("balajistudyk8s@gmail.com")
Password = driver.find_element(By.XPATH,"//input[@id='Password']")
Password.send_keys("Pragalbha@1311")

#Browser sleep time
time.sleep(3)

#Login Button
Login_button= driver.find_element(By.XPATH,"//input[@value='Log in']")
Login_button.click()

#Browser sleep time
time.sleep(3)

#Product Search
Product=driver.find_element(By.XPATH,"//input[@id='small-searchterms']")
Product.send_keys("Laptop")
#Browser sleep time
time.sleep(3)
Product.send_keys(Keys.ARROW_DOWN)
Product.send_keys(Keys.ENTER)

#Browser sleep time
time.sleep(3)

#add to cart
Product_add_to_cart=driver.find_element(By.XPATH,"//input[@id='add-to-cart-button-31']")
Product_add_to_cart.click()

#Browser sleep time
time.sleep(3)
'''
Cart_Message=driver.find_element(By.XPATH,"//p[@class='content']")
print(Cart_Message.text)
'''
shopping_cart = driver. find_element(By. XPATH,"//span[@class='cart-qty']")
#print("Product Quantity:",shopping_cart.text)

#Browser sleep time
time.sleep(3)

shopping_cart.click()

#Estimate Shipping
select_country = driver.find_element(By.ID,"CountryId")
country_select = Select(select_country)
country_select.select_by_visible_text("India")
zip_code = driver.find_element(By.XPATH,"//input[@id='ZipPostalCode']")
zip_code.clear()
zip_code.send_keys("600126")
estimate_shipping=driver.find_element(By.NAME,"estimateshipping")
estimate_shipping.click()
term_condition=driver.find_element(By.XPATH,"//input[@id='termsofservice']")
term_condition.click()
check_out=driver.find_element(By.XPATH,"//button[@id='checkout']")
check_out.click()

#Billing information
select_billing_address=driver.find_element(By.XPATH,"//select[@id='billing-address-select']")

select_billing_address.send_keys(Keys.ARROW_DOWN)
select_billing_address.send_keys(Keys.ENTER)

billing_country=driver.find_element(By.ID,"BillingNewAddress_CountryId")
select_billing = Select(billing_country)
select_billing.select_by_visible_text("India")
billing_city=driver.find_element(By.ID,"BillingNewAddress_City")
billing_city.send_keys("Tamil Nadu")
billing_Address=driver.find_element(By.ID,"BillingNewAddress_Address1")
billing_Address.send_keys("10/196,Vengaivasal,Chennai")
postal_code=driver.find_element(By.ID,"BillingNewAddress_ZipPostalCode")
postal_code.send_keys("600126")
mobile_number=driver.find_element(By.ID,"BillingNewAddress_PhoneNumber")
mobile_number.send_keys("+911")
driver.find_element(By.XPATH,"//input[@title='Continue']").click()

#driver.find_element(By.NAME,"save-address-btn").click()
driver.find_element(By.XPATH,"(//input[@title='Continue'])[2]").click()

select_shipping_method=driver.find_element(By.XPATH,"//input[@class='button-1 shipping-method-next-step-button']")
select_shipping_method.click()

time.sleep(5)

select_payment_type=driver.find_element(By.XPATH,"//input[@id='paymentmethod_2']")
select_payment_type.click()

select_payment_method=driver.find_element(By.XPATH,"//input[@class='button-1 payment-method-next-step-button']")
select_payment_method.click()

card_type=driver.find_element(By.ID,"CreditCardType")
select_type = Select(card_type)
select_type.select_by_visible_text("Visa")
card_holder_name=driver.find_element(By.NAME,"CardholderName")
card_holder_name.send_keys("Balaji K D")
card_number=driver.find_element(By.ID,"CardNumber")
card_number.send_keys("4893772529080489")
ExpireMonth=driver.find_element(By.ID,"ExpireMonth")
select_month = Select(ExpireMonth)
select_month.select_by_visible_text("03")
ExpireYear=driver.find_element(By.ID,"ExpireYear")
select_year = Select(ExpireYear)
select_year.select_by_visible_text("2026")
card_code= driver.find_element(By.ID,"CardCode")
card_code.send_keys("458")
payment=driver.find_element(By.XPATH,"//input[@class='button-1 payment-info-next-step-button']")
payment.click()
order_confirmation= driver.find_element(By.XPATH,"//input[@class='button-1 confirm-order-next-step-button']")
order_confirmation.click()
order_message=driver.find_element(By.XPATH,"//div[@class='title']")
print(order_message.text)
order_number=driver.find_element(By.XPATH,"//ul[@class='details']")
print(order_number.text)