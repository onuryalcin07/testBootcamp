import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class chromedrivermanager(unittest.TestCase):

    def initalizeDriver(self):
        chrome_options = Options()
        chrome_options.add_argument('--disable-notifications')
        chrome_options.add_argument('--disable-popup-blocking')
        chrome_options.add_argument('--incognito')
        self.driver = webdriver.Chrome(chrome_options)
        self.driver.maximize_window()

    def quitDriver(self):
        self.driver.quit()