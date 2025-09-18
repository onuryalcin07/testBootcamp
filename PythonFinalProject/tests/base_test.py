import unittest

from driver.chromedrivermanager import chromedrivermanager


class BaseTest(unittest.TestCase):
    def setUp(self):
        chromedrivermanager.initalizeDriver(self)

    def tearDown(self):
        chromedrivermanager.quitDriver(self)