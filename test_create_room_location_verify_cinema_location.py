import os
from os import MFD_ALLOW_SEALING

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, WebDriverException
import time  # Importing time module for sleep
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
import random
import string
import re
from PIL import Image

class TestCheckout():
    def setup_method(self, method):
        try:
            service = Service('/usr/bin/chromedriver')
            options = webdriver.ChromeOptions()
            options.add_argument('--window-size = 1728,1080')

            self.driver = webdriver.Chrome(service=service, options=options)

        except Exception as e:
            print(f"An error occurred while initializing the WebDriver: {str(e)}")

    def teardown_method(self, method):
        self.driver.quit()
    def wait_for_element_visible(self, by, value, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((by, value)))

    def wait_for_element_clickable(self, by, value, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable((by, value)))

    def login_form_shopify(self):
        self.driver.get("https://admin.shopify.com")
        try:
            email_field = self.wait_for_element_visible(By.ID, "account_email")
            email_field.clear()
            email_field.send_keys("maiphg95@gmail.com")

            login_button = self.wait_for_element_clickable(By.CLASS_NAME, "login-button")
            login_button.click()

            password_field = self.wait_for_element_visible(By.ID, "account_password")
            password_field.clear()
            password_field.send_keys("Phuong@0402")

            submit_button = self.wait_for_element_clickable(By.NAME, "commit")
            submit_button.click()

            print(f'Login successful!')
        except Exception as e:
            print(f'Login failed: {str(e)}')
    def test_create_location(self):
        self.login_form_shopify()
        try:
            self.driver.get ("https://admin.shopify.com/store/phuong-do-422/apps/event-seat-booking/install/event-seat-booking")
            self.driver.set_window_size(1656, 1016)


            wait = WebDriverWait(self.driver, 10)  # Wait up to 10 seconds

            time.sleep(25)

            self.driver.switch_to.frame(0)
            self.wait_for_element_clickable(By.XPATH, "//button[.//span[contains(text(), 'Setup cinema location')]]").click()

            cinema_title = "Location Phuong"
            label = wait.until(EC.presence_of_element_located((By.XPATH, "//label[contains(text(), 'Cinema Title')]")))
            input_field = label.find_element(By.XPATH, "../../..//input")
            input_field.send_keys(cinema_title)
            label = wait.until(EC.presence_of_element_located((By.XPATH, "//label[contains(text(), 'Address')]")))

            input_field = label.find_element(By.XPATH, "../../..//input")
            input_field.send_keys("Address 100")
            label = wait.until(EC.presence_of_element_located((By.XPATH, "//label[contains(text(), 'Latitude')]")))

            input_field = label.find_element(By.XPATH, "../../..//input")
            input_field.send_keys("12.56")
            label = wait.until(EC.presence_of_element_located((By.XPATH, "//label[contains(text(), 'Longitude')]")))

            input_field = label.find_element(By.XPATH, "../../..//input")
            input_field.send_keys("132.56")

            add_row_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[.//span[contains(text(), 'Add Row')]]")))
            add_row_button.click()
            time.sleep(5)

            rooms_heading = wait.until(EC.presence_of_element_located((By.XPATH, "//h2[text()='Rooms']")))

            parent_element = rooms_heading.find_element(By.XPATH, "../../..")

            self.fill_table_rows_with_cell_navigation(parent_element, wait)
            print("Test executed successfully.")

            submit_button = wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[.//span[contains(text(), 'Submit')]]"))
            )
            submit_button.click()
            time.sleep(40)
            time.sleep(5)

            if self.verify_title_persisted(cinema_title):
                print("Test PASSED: Cinema location created and verified successfully")
                assert True
            else:
                print("Test FAILED: Could not verify cinema location ")
                assert False
        except:
            print(f'Error')

    def fill_table_rows_with_cell_navigation(self, parent_element, wait):
        table = parent_element.find_element(By.XPATH, ".//table[contains(@class, 'Polaris-IndexTable__Table')]")

        rows = table.find_elements(By.XPATH, ".//tbody/tr")

        for index, row in enumerate(rows):
            room_title_cell = row.find_element(By.XPATH, ".//td[1]")
            capacity_cell = row.find_element(By.XPATH, ".//td[2]")
            description_cell = row.find_element(By.XPATH, ".//td[3]")
            floor_cell = row.find_element(By.XPATH, ".//td[4]")

            room_title_input = room_title_cell.find_element(By.XPATH, ".//input[@type='text']")
            room_title_input.clear()
            room_title_input.send_keys(f"Room {index + 1}")

            capacity_input = capacity_cell.find_element(By.XPATH, ".//input[@type='number']")
            capacity_input.clear()
            capacity_input.send_keys(str(10 * (index + 1)))

            description_input = description_cell.find_element(By.XPATH, ".//input[@type='text']")
            description_input.clear()
            description_input.send_keys(f"Description for Room {index + 1}")

            floor_input = floor_cell.find_element(By.XPATH, ".//input[@type='number']")
            floor_input.clear()
            floor_input.send_keys(str(index + 1))

        print("Table rows filled successfully.")

        submit_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[.//span[contains(text(), 'Submit')]]"))
        )
        submit_button.click()
        print("Form submitted successfully.")

        time.sleep(5)
    def verify_title_persisted(self, title_to_verify):
        try:
            self.driver.get("https://admin.shopify.com/store/phuong-do-422/apps/event-seat-booking/install/event-seat-booking")
            self.driver.set_window_size(1656, 1016)

            time.sleep(25)

            self.driver.switch_to.frame(0)
            self.wait_for_element_clickable(By.XPATH,"//button[.//span[contains(text(), 'Cinema location Management')]]").click()

            wait = WebDriverWait(self.driver, 10)
            cinema_list = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "Polaris-ResourceList")))

            cinema_items = cinema_list.find_elements(By.TAG_NAME, "li")
            cinema_found = False
            matching_items = []
            for item in cinema_items:
                cinema_box = item.find_element(By.XPATH, ".//div[contains(@class, 'Polaris-Box')]")
                cinema_title = cinema_box.find_element(By.XPATH, ".//div").text.strip()

                if title_to_verify in cinema_title:
                    print(f"Cinema title containing '{title_to_verify}' found in the list: {cinema_title}")
                    cinema_found = True
                    try:
                        item_id = cinema_box.get_attribute('id')
                        matching_items.append({
                            'item': item,
                            'id': item_id,
                            'title': cinema_title
                        })
                    except Exception as e:
                        print(f"Error getting ID for cinema '{cinema_title}': {str(e)}")
            if not cinema_found:
                print(f"Cinema title '{title_to_verify}' not found in the list.")
                return False
            if len(matching_items) > 1:
                selected_item = max(matching_items, key=lambda x: x['id'])
                print(f"Multiple matches found. Selecting cinema with highest ID: {selected_item['id']}")
            else:
                selected_item = matching_items[0]
            try:
                edit_link = selected_item['item'].find_element(By.XPATH,
                                                               ".//span[contains(@class, 'Polaris-Button__Text') and text()='Edit']")
                edit_link.click()
                time.sleep(15)
                print(f"Clicked the 'Edit' link for cinema '{selected_item['title']}' with ID: {selected_item['id']}")

            except Exception as e:
                print(f"Error while clicking 'Edit' for cinema '{selected_item['title']}': {str(e)}")
                return False
        except TimeoutException:
            print("Timeout while waiting for cinema list to load.")
        except Exception as e:
            print(f"An error occurred while verifying the title: {str(e)}")
if __name__ == "__main__":
    pytest.main()
