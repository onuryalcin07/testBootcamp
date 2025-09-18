from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

from pages.base_page import BasePage

class LeverPage(BasePage):
    JOB_POSITION_TITLE = (By.XPATH, "//div[@class='posting-headline']/h2")

    def verify_job_title_on_lever(self):
        """Verifies that the job title on the Lever page contains "quality assurance" (case-insensitive)."""
        element = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(self.JOB_POSITION_TITLE)
        )
        if "quality assurance" in element.text.lower():
            return True
        else:
            self.take_screenshot("invalid_job_title_on_lever")
            return False


