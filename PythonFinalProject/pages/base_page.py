import os

from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By


class BasePage(object):

    COOKIE_BAR_REJECT_BUTTON = (By.XPATH, '//*[@id="wt-cli-reject-btn"]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def navigate(self, url):
        """Navigates the browser to the specified URL."""
        self.driver.get(url)

    def find(self, *locator):
        """Finds and returns a single web element using the given locator."""
        return WebDriverWait(self.driver, 10).until(ec.presence_of_element_located(locator))

    def click_element(self, *locator):
        """Waits until the specified element is clickable, then clicks it."""
        try:
            element = WebDriverWait(self.driver, 10).until(ec.element_to_be_clickable(locator))
            element.click()
        except Exception as e:
            self.take_screenshot("not click")
            return False

    def hover_element(self, *locator):
        """Moves the mouse pointer over the specified element (hover action)."""
        element = self.find(*locator)
        hover = ActionChains(self.driver).move_to_element(element)
        hover.perform()

    def get_current_url(self):
        """Returns the current URL loaded in the browser."""
        return self.driver.current_url

    def scroll_to_and_wait_visible(self, locator):
        """Scrolls to the specified element and waits until it becomes visible."""
        element = self.find(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'auto', block: 'center'});", element)
        WebDriverWait(self.driver, 10).until(ec.visibility_of(element))
        return element

    def close_cookies(self):
        """Clicks on the cookie consent bar to close or accept cookies."""
        return self.click_element(*self.COOKIE_BAR_REJECT_BUTTON)

    def switch_latest_tab(self):
        """ Switches the WebDriver context to the most recently opened browser tab or window."""
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[-1])

    def take_screenshot(self, file_name: str):
        """Takes a screenshot of the current browser window and saves it to a "fail_screenshots" directory."""
        screenshots_dir = os.path.join(os.getcwd(), "fail_screenshots")
        os.makedirs(screenshots_dir, exist_ok=True)

        screenshot_path = os.path.join(screenshots_dir, f"{file_name}.png")

        try:
            self.driver.save_screenshot(screenshot_path)
            print(f"Screenshot saved to: {screenshot_path}")
        except Exception as e:
            print(f"Failed to take screenshot: {e}")


