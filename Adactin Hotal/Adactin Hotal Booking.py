import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

options = Options()
options.add_experimental_option("detach", True)

#Lanch Browser
chrome_driver = webdriver.Chrome(options=options)
chrome_driver.maximize_window() #Maximize the browser window

#Sleep Time
time.sleep(3)

chrome_driver.get("https://adactinhotelapp.com/") #Lanch the URL in chrome browser

#Login Details

user_name=chrome_driver.find_element(By.NAME,"username")
user_name.clear()
user_name.send_keys("Balaji1809")
pass_word=chrome_driver.find_element(By.ID,"password")
pass_word.clear()
pass_word.send_keys("Pragalbha@1311")
login_button=chrome_driver.find_element(By.ID,"login")
login_button.click()

#Sleep Time
time.sleep(3)

#Room Booking process
location=chrome_driver.find_element(By.ID,"location")
select=Select(location)
select.select_by_visible_text("London")

#Sleep Time
time.sleep(3)

#Hotel selection
hotel=chrome_driver.find_element(By.ID,"hotels")
hotel_select=Select(hotel)
hotel_select.select_by_value("Hotel Hervey")

#Sleep Time
time.sleep(3)

#Find Room type
room=chrome_driver.find_element(By.ID,"room_type")
room_type=Select(room)
room_type.select_by_visible_text("Deluxe")

#Sleep Time
time.sleep(3)

# Room selection
no_of_room=chrome_driver.find_element(By.ID,"room_nos")
room_select=Select(no_of_room)
room_select.select_by_visible_text("2 - Two")

#Sleep Time
time.sleep(3)

#Room check in/check out details
check_in=chrome_driver.find_element(By.ID,"datepick_in")
check_in.click()
check_in.clear()
check_in.send_keys("15/12/2025")
check_out=chrome_driver.find_element(By.ID,"datepick_out")
check_out.click()
check_out.clear()
check_out.send_keys("17/12/2025")

#Sleep Time
time.sleep(3)

#Select room members
room_members=chrome_driver.find_element(By.ID,"adult_room")
member_count=Select(room_members)
member_count.select_by_visible_text("4 - Four")

#Sleep Time
time.sleep(3)

click_search=chrome_driver.find_element(By.XPATH,"//input[@name='Submit']")
click_search.click()

#Sleep Time
time.sleep(3)

#select room
pick_room= chrome_driver.find_element(By.ID,"radiobutton_0")
pick_room.click()

#Sleep Time
time.sleep(3)

booking_continue=chrome_driver.find_element(By.ID,"continue")
booking_continue.click()

#Sleep Time
time.sleep(3)

#Enterin details
first_name=chrome_driver.find_element(By.ID,"first_name")
first_name.send_keys("Balaji")

Last_name=chrome_driver.find_element(By.ID,"last_name")
Last_name.send_keys("K D")

billing_address= chrome_driver.find_element(By.NAME,"address")
billing_address.send_keys("123 Main Street")

#entering card details
card_number= chrome_driver.find_element(By.NAME,"cc_num")
card_number.send_keys("4561 2548 2154 5489")

card_type= chrome_driver.find_element(By.NAME,"cc_type")
select_type=Select(card_type)
select_type.select_by_visible_text("VISA")

#card expiry year and month
card_expiry_month= chrome_driver.find_element(By.NAME,"cc_exp_month")
select_month=Select(card_expiry_month)
select_month.select_by_index(3)

card_expiry_year= chrome_driver.find_element(By.NAME,"cc_exp_year")
select_year=Select(card_expiry_year)
select_year.select_by_index(17)

card_ccv= chrome_driver.find_element(By.NAME,"cc_cvv")
card_ccv.send_keys("454")

booking_button= chrome_driver.find_element(By.NAME,"book_now")
booking_button.click()

#Sleep Time
time.sleep(5)

welcome_message=chrome_driver.find_element(By.XPATH,"(//td[@class='welcome_menu'])[1]")
order_id=chrome_driver.find_element(By.ID,"order_no")
order_number=order_id.get_attribute("value")
print(welcome_message.text,"! ","Your Order ID is:",order_number)









