from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

from pages.base_page import BasePage
from pages.careers_page import CareersPage


class HomePage(BasePage):
    COMPANY_DROPDOWN = (By.XPATH, "//a[@id='navbarDropdownMenuLink' and contains(text(), 'Company')]")
    CAREERS_SUBMENU = (By.XPATH, "//a[@class='dropdown-sub' and contains(text(), 'Careers')]")
    BASE_URL = "https://useinsider.com/"
    INSIDER_LOGO = (By.XPATH, "//img[@alt='insider_logo']")

    def get_home_page(self):
        """Navigates the browser to the home page using the base URL."""
        self.navigate(self.BASE_URL)

    def is_insider_logo_displayed(self):
        """Waits until the Insider logo element is visible on the page and returns its visibility status."""
        element = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(self.INSIDER_LOGO)
        )
        return element.is_displayed()

    def hover_company_dropdown(self):
        """Performs a hover action over the company dropdown menu element."""
        self.hover_element(*self.COMPANY_DROPDOWN)

    def click_careers_submenu(self):
        """Waits until the Careers submenu is clickable, then clicks it."""
        WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(self.CAREERS_SUBMENU)
        )
        self.click_element(*self.CAREERS_SUBMENU)

    def navigate_careers_page(self):
        """Navigates to the Careers page by hovering over the company dropdown and clicking the Careers submenu."""
        self.hover_company_dropdown()
        self.click_careers_submenu()
        return CareersPage(self.driver)

