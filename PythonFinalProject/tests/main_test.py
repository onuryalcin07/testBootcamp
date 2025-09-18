from pages.home_page import HomePage
from pages.job_list_page import JobListPage
from pages.lever_page import LeverPage
from tests.base_test import BaseTest


class MainTest(BaseTest):
    def test_check_qa_jobs_redirection_and_validation(self):
        home_page = HomePage(self.driver)
        home_page.get_home_page()
        self.assertEqual(home_page.BASE_URL, home_page.get_current_url(), "You are not on the homepage!")
        self.assertTrue(home_page.is_insider_logo_displayed(), "Homepage did not load!")
        home_page.close_cookies()

        careers_page = home_page.navigate_careers_page()
        self.assertTrue(careers_page.get_current_url().startswith(careers_page.CAREERS_PAGE_URL),"Failed to open the Careers page!")
        self.assertTrue(careers_page.are_blocks_displayed(), "Blocks are not visible!")

        quality_assurance_page = careers_page.navigate_quality_assurance_page()
        self.assertTrue(quality_assurance_page.get_current_url().startswith(quality_assurance_page.QA_PAGE_URL), "Failed to open the QA page!")
        self.assertTrue(quality_assurance_page.is_qa_title_displayed(), "The page did not load correctly!")

        quality_assurance_page.click_careers_see_all_qa_jobs()
        job_list_page = JobListPage(self.driver)
        self.assertTrue(job_list_page.is_job_title_displayed(), "The page did not load!")

        job_list_page.wait_until_list_shown()
        job_list_page.select_istanbul_location()
        job_list_page.select_qa_department()
        self.assertTrue(job_list_page.verify_jobs_are_listed(), "Job listings did not appear!")
        self.assertTrue(job_list_page.verify_jobs_details(), "The product card did not match!")
        job_list_page.select_first_job()
        job_list_page.switch_latest_tab()
        self.assertTrue(job_list_page.get_current_url().startswith(job_list_page.LEVER_PAGE_URL),"Redirect is not correct!")

        lever_page = LeverPage(self.driver)
        self.assertTrue(lever_page.verify_job_title_on_lever(),"Job title not matched!")


