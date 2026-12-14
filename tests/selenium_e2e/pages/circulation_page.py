# -*- coding: utf-8 -*-
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
from .locators import CirculationLocators


class CirculationPage(BasePage):
    def load_my_books(self):
        return self.open("/circulation/my-books/")

    def get_loan_rows_data(self):
        self.load_my_books()
        rows = self.driver.find_elements(*CirculationLocators.LOAN_ROWS)
        result = []
        for r in rows:
            cols = [(td.get_attribute("innerText") or td.text or "").strip() for td in r.find_elements(By.TAG_NAME, "td")]
            if cols:
                result.append(cols)
        return result

    def click_renew_for_book(self, partial_title: str):
        self.load_my_books()
        rows = self.driver.find_elements(*CirculationLocators.LOAN_ROWS)
        for r in rows:
            txt = (r.get_attribute("innerText") or r.text or "").lower()
            if partial_title.lower() in txt:
                btn = r.find_element(By.CSS_SELECTOR, "form[action*='/circulation/renew/'] button")
                self.driver.execute_script("arguments[0].click();", btn)
                self.wait.until(EC.staleness_of(r))
                self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
                return
        raise AssertionError(f"Active/Overdue loan row for '{partial_title}' not found")

    def click_return_for_book(self, partial_title: str):
        self.load_my_books()
        rows = self.driver.find_elements(*CirculationLocators.LOAN_ROWS)
        for r in rows:
            txt = (r.get_attribute("innerText") or r.text or "").lower()
            if partial_title.lower() in txt:
                btn = r.find_element(By.CSS_SELECTOR, "form[action*='/circulation/return/'] button")
                self.driver.execute_script("arguments[0].click();", btn)
                self.wait.until(EC.staleness_of(r))
                self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
                return
        raise AssertionError(f"Active/Overdue loan row for '{partial_title}' not found")
