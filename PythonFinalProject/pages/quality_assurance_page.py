from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

from pages.base_page import BasePage


class QualityAssurancePage(BasePage):
    CAREERS_SEE_ALL_QA_JOBS = (By.CSS_SELECTOR, 'a[href*="qualityassurance"]')
    QA_PAGE_URL = 'https://useinsider.com/careers/quality-assurance/'
    QA_TITLE = (By.XPATH, '//h1[contains(@class, "big-title") and contains(text(), "Quality Assurance")]')

    def click_careers_see_all_qa_jobs(self):
        """Clicks on the 'See All QA Jobs' button or link on the Careers page."""
        self.click_element(*self.CAREERS_SEE_ALL_QA_JOBS)

    def is_qa_title_displayed(self):
        """Waits until the QA title element is visible on the page and returns its displayed status."""
        element = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(self.QA_TITLE)
        )
        return element.is_displayed()