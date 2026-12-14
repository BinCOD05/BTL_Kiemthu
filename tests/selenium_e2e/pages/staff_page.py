# -*- coding: utf-8 -*-
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
from .locators import StaffLocators


class StaffPage(BasePage):
    def load_dashboard(self):
        return self.open("/staff-dashboard/")

    def get_stat_metrics(self) -> dict:
        self.load_dashboard()
        self.wait_present(StaffLocators.STAT_CARDS)
        cards = self.driver.find_elements(*StaffLocators.STAT_CARDS)
        metrics = {}
        for c in cards:
            label = (c.find_element(By.TAG_NAME, "h6").get_attribute("innerText") or "").strip()
            val = (c.find_element(By.TAG_NAME, "h3").get_attribute("innerText") or "").strip()
            metrics[label] = val
        return metrics

    def submit_edit_reader_limit(self, reader_id: int, limit_value: str):
        self.open(f"/readers/{reader_id}/edit/")
        inp = self.wait_present(StaffLocators.BORROWING_LIMIT_INPUT)
        self.driver.execute_script("arguments[0].removeAttribute('min'); arguments[0].value = '';", inp)
        inp.clear()
        inp.send_keys(limit_value)
        btn = self.wait_present(StaffLocators.SUBMIT_BTN)
        self.driver.execute_script("arguments[0].click();", btn)
        self.wait.until(EC.staleness_of(btn))
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
