from selenium.common import StaleElementReferenceException, TimeoutException, InvalidSelectorException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

from pages.base_page import BasePage


class JobListPage(BasePage):
    FILTER_BY_LOCATION = (By.XPATH, "//span[@id='select2-filter-by-location-container' and @role='textbox']")
    FILTER_BY_DEPARTMENT = (By.XPATH, "//span[@id='select2-filter-by-department-container' and @role='textbox']")
    LOCATION_OPTION_ISTANBUL = (By.XPATH, "//*[contains(@class, 'job-location') and contains(@class, 'istanbul-turkiye')]")
    JOB_OPTION_QA = (By.XPATH, "//*[contains(@class, 'job-team') and contains(@class, 'qualityassurance')]")
    JOB_CARD_QA_ISTANBUL = (By.CSS_SELECTOR, "div.position-list-item.qualityassurance.istanbul-turkiye")
    VIEW_ROLE = (By.XPATH, "//div[contains(@class, 'position-list-item')]//a[normalize-space(text())='View Role']")
    JOB_TITLE = (By.XPATH, '//h3[@class="mb-0" and contains(., "Browse") and contains(., "Open Positions")]')
    LEVER_PAGE_URL = "https://jobs.lever.co/useinsider/"
    JOB_CARD_WRAPPER = (By.XPATH, '//div[contains(@class, "position-list-item-wrapper")]')

    def wait_until_list_shown(self):
        """Waits until all job card elements are visible on the page, then checks if there are more than
         10 such elements."""
        elements = WebDriverWait(self.driver, 20).until(
            ec.visibility_of_all_elements_located(self.JOB_CARD_WRAPPER)
        )
        return len(elements) > 0

    def is_job_title_displayed(self):
        """Waits until the job title element is visible on the page and returns its displayed status."""
        element = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(self.JOB_TITLE)
        )
        return element.is_displayed()

    def select_istanbul_location(self):
        """Attempts to select 'Istanbul' from the location filter with retries."""
        retries = 3
        for _ in range(retries):
            try:
                self.click_element(*self.FILTER_BY_LOCATION)
                WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.LOCATION_OPTION_ISTANBUL))
                self.click_element(*self.FILTER_BY_LOCATION)
                break
            except TimeoutException:
                continue
        self.click_element(*self.LOCATION_OPTION_ISTANBUL)

    def select_qa_department(self):
        """Attempts to select the 'Quality Assurance' department from the department filter with retries."""
        retries = 3
        for _ in range(retries):
            try:
                self.click_element(*self.FILTER_BY_DEPARTMENT)
                WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.JOB_OPTION_QA))
                self.click_element(*self.FILTER_BY_DEPARTMENT)
                break
            except TimeoutException:
                continue
        self.click_element(*self.JOB_OPTION_QA)

    def verify_jobs_are_listed(self):
        """Verifies that QA job cards located in Istanbul are listed on the page."""
        try:
            elements = WebDriverWait(self.driver, 10).until(
                ec.visibility_of_all_elements_located(self.JOB_CARD_QA_ISTANBUL)
            )
            if len(elements) == 0:
                self.take_screenshot("no_filtered_qa_job_listed")
                return False
            return True

        except (TimeoutException, InvalidSelectorException):
            self.take_screenshot("timeout_no_qa_jobs_found")
            return False


    def verify_jobs_details(self):
        """Verifies the details of all QA job listings in Istanbul."""
        job_elements = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_all_elements_located(self.JOB_CARD_QA_ISTANBUL)
        )
        for job in job_elements:
            position_title = job.find_element(By.CSS_SELECTOR, "p.position-title").text
            department = job.find_element(By.CSS_SELECTOR, "span.position-department").text
            location = job.find_element(By.CSS_SELECTOR, "div.position-location").text

            if "Quality Assurance" not in position_title:
                self.take_screenshot(f"invalid_position")
                return False

            if "Quality Assurance" not in department:
                self.take_screenshot(f"invalid_department")
                return False

            if "Istanbul" not in location and "Turkey" not in location:
                self.take_screenshot(f"invalid_location")
                return False

        return True

    def select_first_job(self):
        """Selects the first QA job card located in Istanbul, scrolls to it, and clicks the "View Role" button."""
        job_elements = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_all_elements_located(self.JOB_CARD_QA_ISTANBUL)
        )

        ActionChains(self.driver).move_to_element(job_elements[0]).perform()
        self.click_element(*self.VIEW_ROLE)

