# -*- coding: utf-8 -*-
from .base_page import BasePage
from .locators import LoginLocators


class LoginPage(BasePage):
    def load(self):
        return self.open("/login/")

    def login(self, username: str, password: str, expect_success: bool = True):
        self.load()
        u = self.wait_visible(LoginLocators.USERNAME_INPUT)
        u.clear()
        u.send_keys(username)
        p = self.wait_visible(LoginLocators.PASSWORD_INPUT)
        p.clear()
        p.send_keys(password)
        btn = self.wait_clickable(LoginLocators.SUBMIT_BTN)
        self.driver.execute_script("arguments[0].click();", btn)
        if expect_success:
            self.wait.until(lambda d: "/login/" not in d.current_url)
        else:
            self.wait_visible(LoginLocators.ALERT_MSG)

    def logout(self):
        self.open("/logout/")

    def get_alert_text(self) -> str:
        el = self.wait_present(LoginLocators.ALERT_MSG)
        return (el.get_attribute("innerText") or el.text or "").strip()
