from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.quality_assurance_page import QualityAssurancePage


class CareersPage(BasePage):
    CAREERS_PAGE_URL = 'https://useinsider.com/careers/'
    LOCATION_BLOCK = (By.XPATH, "(//div[contains(@class, 'col-12 mt-3 mt-md-5 pt-md-5')]"
                                "//div[contains(@class, 'location-slider')])")
    TEAMS_BLOCK = (By.XPATH, "//div[contains(@class, 'col-12 d-flex flex-wrap p-0 career-load-more')]")
    LIFE_AT_INSIDER_BLOCK = (By.XPATH, "//div[normalize-space(@class)='elementor-main-swiper swiper-container swiper-container-initialized swiper-container-horizontal']")
    QA_PAGE_URL = 'https://useinsider.com/careers/quality-assurance/'

    def is_location_block_displayed(self):
        """Scrolls to the location block element, waits until it is visible, and returns whether it is displayed
        on the page."""
        element = self.scroll_to_and_wait_visible(self.LOCATION_BLOCK)
        return element.is_displayed()

    def is_teams_block_displayed(self):
        """Scrolls to the teams block element, waits until it is visible, and returns whether it is displayed
        on the page."""
        element = self.scroll_to_and_wait_visible(self.TEAMS_BLOCK)
        return element.is_displayed()

    def is_life_at_insider_block_displayed(self):
        """Scrolls to the 'Life at Insider' block element, waits until it is visible, and returns whether it is
        displayed on the page."""
        element = self.scroll_to_and_wait_visible(self.LIFE_AT_INSIDER_BLOCK)
        return element.is_displayed()

    def navigate_quality_assurance_page(self):
        """Navigates the browser to the Quality Assurance page using the predefined QA page URL."""
        self.navigate(self.QA_PAGE_URL)
        return QualityAssurancePage(self.driver)

    def are_blocks_displayed(self):
        """Checks if the Location, Teams, and Life at Insider blocks are all displayed on the page."""
        try:
            return (
                    self.is_teams_block_displayed() and
                    self.is_location_block_displayed() and
                    self.is_life_at_insider_block_displayed()
            )
        except Exception as e:
            self.take_screenshot("blocks_not_displayed")
            return False

