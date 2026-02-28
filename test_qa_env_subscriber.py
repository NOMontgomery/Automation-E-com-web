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
from config import qa_url



class TestQAEnvSuberscriber:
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

    def test_qa_int2_1606(self):
        mark = 0
        for driver in self.drivers:
            self.browser_setup(driver)
            driver.get(qa_url)
            assert driver.current_url == qa_url
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_Int2_1606_QA_env.jpg')
                screenshot = Image.open('Chrome_SS/chrome_Int2_1606_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_Int2_1606_QA_env.jpg')
                screenshot = Image.open('Firefox_SS/firefox_Int2_1606_QA_env.jpg')
            screenshot.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def test_qa_int2_1608(self):
        mark = 0
        for driver in self.drivers:
            action = ActionChains(driver)
            self.browser_setup(driver)
            driver.get(qa_url)
            self.sign_up(driver)
            time.sleep(3)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_sign_up_completed_Int2_1608_QA_env.jpg')
                screenshot = Image.open('Chrome_SS/chrome_sign_up_completed_Int2_1608_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_sign_up_completed_Int2_1608_QA_env.jpg')
                screenshot = Image.open('Firefox_SS/firefox_sign_up_completed_Int2_1608_QA_env.jpg')
            screenshot.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def test_qa_int2_1607(self):
        mark = 0
        for driver in self.drivers:
            action = ActionChains(driver)
            self.browser_setup(driver)
            driver.get(qa_url)
            sign_in_button = driver.find_element(By.CLASS_NAME, "account")
            sign_in_button.click()
            time.sleep(2)
            self.login(driver)
            time.sleep(2)
            try:
                updated_account_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[1]/div[5]/a[1]"
                updated_account = driver.find_element(By.XPATH, updated_account_xpath)
                if updated_account.is_displayed():
                    print(f'successful login')
            except NoSuchElementException:
                self.sign_up(driver)
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_login_completed_Int2_1607_QA_env.jpg')
                screenshot = Image.open('Chrome_SS/chrome_login_completed_Int2_1607_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_login_completed_Int2_1607_QA_env.jpg')
                screenshot = Image.open('Firefox_SS/firefox_login_completed_Int2_1607_QA_env.jpg')
            screenshot.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def test_qa_int2_1609(self):
        mark = 0
        for driver in self.drivers:
            action = ActionChains(driver)
            self.browser_setup(driver)
            driver.get(qa_url)
            sign_in_button = driver.find_element(By.CLASS_NAME, "account")
            sign_in_button.click()
            time.sleep(2)
            self.login(driver)
            time.sleep(2)
            try:
                updated_account_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[1]/div[5]/a[1]"
                updated_account = driver.find_element(By.XPATH, updated_account_xpath)
                if updated_account.is_displayed():
                    print(f'successful login')
            except NoSuchElementException:
                self.sign_up(driver)
            time.sleep(2)
            search_bar = driver.find_element(By.NAME, "q")
            search_bar.click()
            search_bar.send_keys("apple")
            mag_glass_xpath = "/html/body/div[5]/div[2]/div[2]/section/header/form/button"
            magnifying_glass = driver.find_element(By.XPATH, mag_glass_xpath)
            magnifying_glass.click()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_apple_search_Int2_1609_QA_env.jpg')
                screenshot = Image.open('Chrome_SS/chrome_apple_search_Int2_1609_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_apple_search_Int2_1609_QA_env.jpg')
                screenshot = Image.open('Firefox_SS/firefox_apple_search_Int2_1609_QA_env.jpg')
            screenshot.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def test_qa_int2_1610(self):
        mark = 0
        for driver in self.drivers:
            action = ActionChains(driver)
            self.browser_setup(driver)
            driver.get(qa_url)
            sign_in_button = driver.find_element(By.CLASS_NAME, "account")
            sign_in_button.click()
            time.sleep(2)
            self.login(driver)
            time.sleep(2)
            try:
                updated_account_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[1]/div[5]/a[1]"
                updated_account = driver.find_element(By.XPATH, updated_account_xpath)
                if updated_account.is_displayed():
                    print(f'successful login')
            except NoSuchElementException:
                self.sign_up(driver)
            time.sleep(2)
            home_xpath = "/html/body/div[5]/div[2]/div[2]/section/header/nav/a[1]"
            home = driver.find_element(By.XPATH, home_xpath)
            home.click()
            time.sleep(2)
            spartan = driver.find_element(By.XPATH, "//a[@href='/detail/spartan-ultra/']")
            spartan.click()
            time.sleep(2)
            buy_button = driver.find_element(By.CLASS_NAME, "addcart")
            buy_button.click()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_added_to_cart_Int2_1610_QA_env.jpg')
                screenshot = Image.open('Chrome_SS/chrome_added_to_cart_Int2_1610_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_added_to_cart_Int2_1610_QA_env.jpg')
                screenshot = Image.open('Firefox_SS/firefox_added_to_cart_Int2_1610_QA_env.jpg')
            screenshot.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def test_qa_int2_1611(self):
        mark = 0
        for driver in self.drivers:
            action = ActionChains(driver)
            self.browser_setup(driver)
            driver.get(qa_url)
            sign_in_button = driver.find_element(By.CLASS_NAME, "account")
            sign_in_button.click()
            time.sleep(2)
            self.login(driver)
            time.sleep(2)
            try:
                updated_account_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[1]/div[5]/a[1]"
                updated_account = driver.find_element(By.XPATH, updated_account_xpath)
                if updated_account.is_displayed():
                    print(f'successful login')
            except NoSuchElementException:
                self.sign_up(driver)
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_login_Int2_1611_QA_env.jpg')
                screenshot = Image.open('Chrome_SS/chrome_login_Int2_1611_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_login_Int2_1611_QA_env.jpg')
                screenshot = Image.open('Firefox_SS/firefox_login_Int2_1611_QA_env.jpg')
            time.sleep(2)
            home_xpath = "/html/body/div[5]/div[2]/div[2]/section/header/nav/a[1]"
            home = driver.find_element(By.XPATH, home_xpath)
            home.click()
            time.sleep(2)
            spartan = driver.find_element(By.XPATH, "//a[@href='/detail/spartan-ultra/']")
            spartan.click()
            time.sleep(2)
            buy_button = driver.find_element(By.CLASS_NAME, "addcart")
            buy_button.click()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_items_removed_Int2_1611_QA_env.jpg')
                screenshot2 = Image.open('Chrome_SS/chrome_items_removed_Int2_1611_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_items_removed_Int2_1611_QA_env.jpg')
                screenshot2 = Image.open('Firefox_SS/firefox_items_removed_Int2_1611_QA_env.jpg')
            shopping_cart = driver.find_element(By.CLASS_NAME, "shoppingcart")
            shopping_cart.click()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_shop_cart_before_Int2_1611_QA_env.jpg')
                screenshot3 = Image.open('Chrome_SS/chrome_shop_cart_before_Int2_1611_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_shop_cart_before_Int2_1611_QA_env.jpg')
                screenshot3 = Image.open('Firefox_SS/firefox_shop_cart_before_Int2_1611_QA_env.jpg')
            time.sleep(2)
            remove_cart_button = driver.find_element(By.CLASS_NAME, "fa-times-circle")
            remove_cart_button.click()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_shop_cart_after_Int2_1611_QA_env.jpg')
                screenshot4 = Image.open('Chrome_SS/chrome_shop_cart_after_Int2_1611_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_shop_cart_after_Int2_1611_QA_env.jpg')
                screenshot4 = Image.open('Firefox_SS/firefox_shop_cart_after_Int2_1611_QA_env.jpg')
            screenshot.show()
            screenshot2.show()
            screenshot3.show()
            screenshot4.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def test_qa_int2_1613(self):
        mark = 0
        for driver in self.drivers:
            action = ActionChains(driver)
            self.browser_setup(driver)
            driver.get(qa_url)
            sign_in_button = driver.find_element(By.CLASS_NAME, "account")
            sign_in_button.click()
            time.sleep(2)
            self.login(driver)
            time.sleep(2)
            try:
                updated_account_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[1]/div[5]/a[1]"
                updated_account = driver.find_element(By.XPATH, updated_account_xpath)
                if updated_account.is_displayed():
                    print(f'successful login')
            except NoSuchElementException:
                self.sign_up(driver)
                time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_login_Int2_1613_QA_env.jpg')
                screenshot = Image.open('Chrome_SS/chrome_login_Int2_1613_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_login_Int2_1613_QA_env.jpg')
                screenshot = Image.open('Firefox_SS/firefox_login_Int2_1613_QA_env.jpg')
            time.sleep(2)
            home_xpath = "/html/body/div[5]/div[2]/div[2]/section/header/nav/a[1]"
            home = driver.find_element(By.XPATH, home_xpath)
            home.click()
            time.sleep(2)
            spartan = driver.find_element(By.XPATH, "//a[@href='/detail/spartan-ultra/']")
            spartan.click()
            time.sleep(2)
            buy_button = driver.find_element(By.CLASS_NAME, "addcart")
            buy_button.click()
            time.sleep(2)
            if mark == 0:
                driver.save_screenshot('Chrome_SS/chrome_items_was-added_Int2_1613_QA_env.jpg')
                screenshot2 = Image.open('Chrome_SS/chrome_items_was-added_Int2_1613_QA_env.jpg')
            else:
                driver.save_screenshot('Firefox_SS/firefox_items_was-added_Int2_1613_QA_env.jpg')
                screenshot2 = Image.open('Firefox_SS/firefox_items_was-added_Int2_1613_QA_env.jpg')
            shopping_cart = driver.find_element(By.CLASS_NAME, "shoppingcart")
            shopping_cart.click()
            time.sleep(2)
            submit = driver.find_element(By.NAME, "submit")
            if mark == 0:
                action.move_to_element(submit)
                action.perform()
                driver.save_screenshot('Chrome_SS/chrome_submit_button_not_active_Int2_1613_QA_env.jpg')
                screenshot3 = Image.open('Chrome_SS/chrome_submit_button_not_active_Int2_1613_QA_env.jpg')
            else:
                submit.screenshot('Firefox_SS/firefox_submit_button_not_active_Int2_1613_QA_env.jpg')
                screenshot3 = Image.open('Firefox_SS/firefox_submit_button_not_active_Int2_1613_QA_env.jpg')
            time.sleep(2)
            self.cart_submit(driver)
            time.sleep(2)
            if mark == 0:
                action.scroll_to_element(submit)
                action.perform()
                driver.save_screenshot('Chrome_SS/chrome_submit_button_active_Int2_1613_QA_env.jpg')
                screenshot4 = Image.open('Chrome_SS/chrome_submit_button_active_Int2_1613_QA_env.jpg')
            else:
                action.scroll_to_element(submit)
                submit.screenshot('Firefox_SS/firefox_submit_button_active_Int2_1613_QA_env.jpg')
                screenshot4 = Image.open('Firefox_SS/firefox_submit_button_active_Int2_1613_QA_env.jpg')
            screenshot.show()
            screenshot2.show()
            screenshot3.show()
            screenshot4.show()
            mark += 1
            driver.close()
            time.sleep(3)

    def sign_up(self, driver):
        # This will sign up
        action = ActionChains(driver)
        sign_in_button = driver.find_element(By.CLASS_NAME, "account")
        sign_in_button.click()
        time.sleep(3)
        gender_drop_menu = driver.find_element(By.XPATH,
                                               "/html/body/div[5]/div[2]/div[2]/section/div/div[2]/div/div[1]/div[2]/div/div/div[2]/div/select")
        select_gender = Select(gender_drop_menu)
        select_gender.select_by_value("male")
        first_name_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[2]/div/div[1]/div[3]/div[1]/div/div[2]/input"
        first_name = driver.find_element(By.XPATH, first_name_xpath)
        first_name.click()
        first_name.send_keys(self.first_name)
        last_name_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[2]/div/div[1]/div[3]/div[2]/div/div[2]/input"
        last_name = driver.find_element(By.XPATH, last_name_xpath)
        last_name.click()
        last_name.send_keys(self.last_name)
        email_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[2]/div/div[1]/div[5]/div[1]/div[1]/div[2]/input"
        email = driver.find_element(By.XPATH, email_xpath)
        email.click()
        email.send_keys(Keys.CONTROL, "a")
        email.send_keys(self.email)
        phone_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[2]/div/div[1]/div[5]/div[2]/div/div[2]/input"
        phone = driver.find_element(By.XPATH, phone_xpath)
        phone.click()
        phone.send_keys(self.phone_number)
        pssword_xpaths = ["/html/body/div[5]/div[2]/div[2]/section/div/div[2]/div/div[2]/div/div[1]/div/div[2]/input",
                          "/html/body/div[5]/div[2]/div[2]/section/div/div[2]/div/div[2]/div/div[2]/div/div[2]/input"]
        for xpath in pssword_xpaths:
            passwords = driver.find_elements(By.XPATH, xpath)
            for password in passwords:
                password.click()
                password.send_keys(self.password)
        agree_toggle_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[2]/div/div[3]/div[1]/div"
        agree_toggle = driver.find_element(By.XPATH, agree_toggle_xpath)
        agree_toggle.click()
        submit_button_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[2]/div/div[3]/div[3]/button"
        submit_button = driver.find_element(By.XPATH, submit_button_xpath)
        action.move_to_element(submit_button).click()
        action.perform()
        time.sleep(2)
        """This email may already be in use so in that case this part of the function will switch to login instead"""
        existed_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[2]/div/div[3]/div[2]/div"
        existed = driver.find_element(By.XPATH, existed_xpath)
        if existed.is_displayed():
            self.login(driver)
        else:
            pass

    def login(self, driver):
        action = ActionChains(driver)
        email_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[1]/div/div[1]/div[1]/div[2]/input"
        email = driver.find_element(By.XPATH, email_xpath)
        email.click()
        email.send_keys(Keys.CONTROL, "a")
        email.send_keys(self.email)
        psswrd_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[1]/div/div[1]/div[2]/div[2]/input"
        password = driver.find_element(By.XPATH, psswrd_xpath)
        password.click()
        password.send_keys(self.password)
        time.sleep(2)
        submit_xpath = "/html/body/div[5]/div[2]/div[2]/section/div/div[1]/div/div[1]/div[4]/button"
        submit_button = driver.find_element(By.XPATH, submit_xpath)
        time.sleep(1)
        submit_button.click()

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
        copy_billings = driver.find_elements(By.XPATH, "//a[@class='copy exec']")
        for copy_billing in copy_billings:
            copy_billing.click()
        toggle_agree = driver.find_element(By.XPATH,
                                           "/html/body/div[5]/div[2]/div[2]/section/div[2]/div[2]/div/div[7]/div[3]/div")
        toggle_agree.click()

    def run_test(self):
        # self.test_qa_int2_1606()
        # self.test_qa_int2_1608()
        self.test_qa_int2_1607()
        """Regression Test remaining
        COMPLETED"""


if __name__ == "__main__":
    run = TestQAEnvSuberscriber()
    run.run_test()
