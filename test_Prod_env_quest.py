import time
import pytest
from PIL import Image
from Screenshot import Screenshot
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.select import Select
from selenium.common.exceptions import NoSuchElementException
from config import prod_url as qa_url


class TestQAEnv:
    drivers = [webdriver.Chrome(service=Service(ChromeDriverManager().install())),
               webdriver.Firefox(service=Service(GeckoDriverManager().install()))]
    first_name = "Alex"
    last_name = "Roberts"
    email = "aroberts@hotmail.com"
    phone_number = "1-571-1345-1977"
    street = "400 Army Navy DR."
    zipcode = "22202"
    city = "Alrington"
    password = "Tester01!!!"

    def test_prod_int2_1598(self):
        mark = 0
        for driver in self.drivers:
            self.browser_setup(driver)
            driver.get(qa_url)
            assert driver.current_url == qa_url
            action = ActionChains(driver)
            search_bar = driver.find_element(By.NAME, "q")
            search_bar.click()
            search_bar.send_keys("Apple")
            magnifying_glass = driver.find_element(By.XPATH, "//i[@class='fa fa-search']")
            action.move_to_element(magnifying_glass).click()
            action.perform()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_Int2_1598_PROD_env.jpg')
                screenshot = Image.open('Chrome_SS/chrome_Int2_1598_PROD_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_Int2_1598_PROD_env.jpg')
                screenshot = Image.open('Firefox_SS/firefox_Int2_1598_PROD_env.jpg')
            screenshot.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def test_prod_int2_1601(self):
        mark = 0
        for driver in self.drivers:
            self.browser_setup(driver)
            driver.get(qa_url)
            time.sleep(2)
            assert driver.current_url == qa_url
            action = ActionChains(driver)
            spartan_icon = driver.find_element(By.XPATH, "//a[@href='/detail/spartan-ultra/']")
            spartan_icon.click()
            time.sleep(2)
            buy_button = driver.find_element(By.CLASS_NAME, "addcart")
            buy_button.click()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/Chrome_Int2_1601_PROD_env.jpg')
                screenshot = Image.open('Chrome_SS/Chrome_Int2_1601_PROD_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/Firefox_Int2_1601_PROD_env.jpg')
                screenshot = Image.open('Firefox_SS/Firefox_Int2_1601_PROD_env.jpg')
            screenshot.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def test_prod_int2_1602(self):
        mark = 0
        for driver in self.drivers:
            self.browser_setup(driver)
            driver.get(qa_url)
            action = ActionChains(driver)
            time.sleep(2)
            if driver.current_url == qa_url:
                print(f'pass\n{driver.current_url}')
            else:
                print(f'failed\n actually{driver.current_url}\n{qa_url}')
            items = driver.find_element(By.XPATH, "//a[@href='/detail/spartan-ultra/']")
            items.click()
            buy_button = driver.find_element(By.CLASS_NAME, "addcart")
            action.move_to_element(buy_button).click()
            action.perform()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/Chrome_Int2_1602_PROD_env.jpg')
                screenshot = Image.open('Chrome_SS/Chrome_Int2_1602_PROD_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/Firefox_Int2_1602_PROD_env.jpg')
                screenshot = Image.open('Firefox_SS/Firefox_Int2_1602_PROD_env.jpg')
            screenshot.show()
            cart_button = driver.find_element(By.CLASS_NAME, "shoppingcart")
            action.move_to_element(cart_button).click()
            action.perform()
            time.sleep(2)
            checkout_cart = driver.find_element(By.CLASS_NAME, "checkout")
            assert checkout_cart.text.startswith("Spartan Ultra")
            print(f'{checkout_cart.text}')
            if mark == 0:
                driver.save_screenshot('Chrome_SS/Chrome_checkout_Int2_1602_PROD_env.jpg')
                screenshot2 = Image.open('Chrome_SS/Chrome_checkout_Int2_1602_PROD_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/Firefox_checkout_Int2_1602_PROD_env.jpg')
                screenshot2 = Image.open('Firefox_SS/Firefox_checkout_Int2_1602_PROD_env.jpg')
            screenshot2.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def test_prod_1605(self):
        mark = 0
        for driver in self.drivers:
            self.browser_setup(driver)
            driver.get(qa_url)
            action = ActionChains(driver)
            if driver.current_url == qa_url:
                print(f'PASSED\n{driver.current_url}')
            else:
                print(f'FAILED\n{driver.current_url}')
            vitual_glasses = driver.find_element(By.XPATH, "//a[@href='/detail/virtual-reality-glasses-2/']")
            vitual_glasses.click()
            time.sleep(2)
            black_but_button = driver.find_element(By.XPATH, "//button[@class='detail-buysmall addcart']")
            black_but_button.click()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/Chrome_Int2_1605_PROD_env.jpg')
                screenshot = Image.open('Chrome_SS/Chrome_Int2_1605_PROD_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/Firefox_Int2_1605_PROD_env.jpg')
                screenshot = Image.open('Firefox_SS/Firefox_Int2_1605_PROD_env.jpg')
            cart_button = driver.find_element(By.CLASS_NAME, "shoppingcart")
            cart_button.click()
            time.sleep(2)
            self.cart_submit(driver)
            copy_billings = driver.find_elements(By.XPATH, "//a[@class='copy exec']")
            for copy_billing in copy_billings:
                copy_billing.click()
            toggle_agree = driver.find_element(By.XPATH,
                                               "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[7]/div[3]/div")
            if mark == 0:
                action.move_to_element(toggle_agree).click()
                action.perform()
            else:
                toggle_agree.click()
            submit_button = driver.find_element(By.NAME, "submit")
            if mark == 0:
                action.scroll_to_element(submit_button)
                action.perform()
            else:
                pass
            if mark == 0:
                driver.save_screenshot('Chrome_SS/Chrome_submit_Int2_1605_PROD_env.jpg')
                screenshot2 = Image.open('Chrome_SS/Chrome_submit_Int2_1605_PROD_env.jpg')
            else:
                submit_button.screenshot('Firefox_SS/Firefox_submit_Int2_1605_PROD_env.jpg')
                screenshot2 = Image.open('Firefox_SS/Firefox_submit_Int2_1605_PROD_env.jpg')
            screenshot.show()
            screenshot2.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def test_prod_int2_1642(self):
        mark = 0
        for driver in self.drivers:
            self.browser_setup(driver)
            driver.get(qa_url)
            action = ActionChains(driver)
            if driver.current_url == qa_url:
                print(f'PASSED\n{driver.current_url}')
            else:
                print(f'FAILED\n{driver.current_url}')
            vitual_glasses = driver.find_element(By.XPATH, "//a[@href='/detail/virtual-reality-glasses-2/']")
            vitual_glasses.click()
            time.sleep(2)
            black_but_button = driver.find_element(By.XPATH, "//button[@class='detail-buysmall addcart']")
            black_but_button.click()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/Chrome_Int2_1646_PROD_env.jpg')
                screenshot = Image.open('Chrome_SS/Chrome_Int2_1646_PROD_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/Firefox_Int2_1646_PROD_env.jpg')
                screenshot = Image.open('Firefox_SS/Firefox_Int2_1646_PROD_env.jpg')
            cart_button = driver.find_element(By.CLASS_NAME, "shoppingcart")
            cart_button.click()
            time.sleep(2)
            self.cart_submit(driver)
            copy_billings = driver.find_elements(By.XPATH, "//a[@class='copy exec']")
            for copy_billing in copy_billings:
                copy_billing.click()
            toggle_agree = driver.find_element(By.XPATH,
                                               "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[7]/div[3]/div")
            if mark == 0:
                action.move_to_element(toggle_agree).click()
                action.perform()
            else:
                toggle_agree.click()
            submit_button = driver.find_element(By.NAME, "submit")
            submit_button.click()
            time.sleep(3)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/Chrome_order_detail_pg_Int2_1646_PROD_env.jpg')
                screenshot2 = Image.open('Chrome_SS/Chrome_order_detail_pg_Int2_1646_PROD_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/Firefox_order_detail_pg_Int2_1646_PROD_env.jpg')
                screenshot2 = Image.open('Firefox_SS/Firefox_order_detail_pg_Int2_1646_PROD_env.jpg')
            screenshot.show()
            screenshot2.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def browser_setup(self, driver):
        driver.set_window_position(1566, -1314)
        driver.maximize_window()

    def cart_submit(self, driver):
        first_name = driver.find_element(By.XPATH,
                                         "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[1]/div[1]/div[1]/div/div[2]/input")
        first_name.click()
        first_name.send_keys(self.first_name)
        last_name = driver.find_element(By.XPATH,
                                        "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[1]/div[1]/div[2]/div/div[2]/input")
        last_name.click()
        last_name.send_keys(self.last_name)
        email = driver.find_element(By.XPATH,
                                    "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[1]/div[2]/div[1]/div/div[2]/input")
        email.click()
        email.send_keys(Keys.CONTROL, "a")
        email.send_keys(self.email)
        phone_number = driver.find_element(By.XPATH,
                                           "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[1]/div[2]/div[2]/div/div[2]/input")
        phone_number.click()
        phone_number.send_keys(self.phone_number)
        street = driver.find_element(By.XPATH,
                                     "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[2]/div[2]/div[1]/div/div[2]/input")
        street.click()
        street.send_keys(self.street)
        zip = driver.find_element(By.XPATH,
                                  "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[2]/div[2]/div[2]/div/div[2]/input")
        zip.click()
        zip.send_keys(self.zipcode)
        city = driver.find_element(By.XPATH,
                                   "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[2]/div[3]/div[1]/div/div[2]/input")
        city.click()
        city.send_keys(self.city)
        country = driver.find_element(By.XPATH,
                                      "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[2]/div[3]/div[2]/div/div[2]/input")
        country.click()
        country.send_keys("USA")
        delivery = driver.find_element(By.XPATH,
                                       "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[4]/div[1]/div[2]/div/select")
        select_delivery = Select(delivery)
        select_delivery.select_by_value("UPS")
        payment = driver.find_element(By.XPATH,
                                      "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[4]/div[3]/div[2]/div/select")
        select_payment = Select(payment)
        select_payment.select_by_value("Cash on delivery")
