import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from time import sleep


class LoginTestSuite(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Edge()
        self.driver.get("https://www.saucedemo.com/")
        self.driver.maximize_window()

    def tearDown(self):
        self.driver.quit()

    # Test Case 1: Valid login with correct username and password
    def test_valid_login(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()
        sleep(2)
        self.assertEqual(driver.current_url,
                         "https://www.saucedemo.com/inventory.html")

    # Test Case 2: Invalid login with wrong password
    def test_wrong_password(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("wrong_password")
        driver.find_element(By.ID, "login-button").click()
        sleep(2)
        error = driver.find_element(By.TAG_NAME, "h3").text
        self.assertIn("Epic sadface", error)

    # Test Case 3: Invalid login with wrong username
    def test_wrong_username(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("wrong_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()
        sleep(2)
        error = driver.find_element(By.TAG_NAME, "h3").text
        self.assertIn("Epic sadface", error)

    # Test Case 4: Login with empty username
    def test_empty_username(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()
        sleep(2)
        error = driver.find_element(By.TAG_NAME, "h3").text
        self.assertIn("Username is required", error)

    # Test Case 5: Login with empty password
    def test_empty_password(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("")
        driver.find_element(By.ID, "login-button").click()
        sleep(2)
        error = driver.find_element(By.TAG_NAME, "h3").text
        self.assertIn("Password is required", error)

    # Test Case 6: Login with locked account
    def test_locked_account(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()
        sleep(2)
        error = driver.find_element(By.TAG_NAME, "h3").text
        self.assertIn("locked out", error)


if __name__ == "__main__":
    unittest.main()