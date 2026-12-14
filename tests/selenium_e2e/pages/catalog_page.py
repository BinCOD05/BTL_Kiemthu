# -*- coding: utf-8 -*-
import time
from selenium.webdriver.common.by import By
from .base_page import BasePage
from .locators import CatalogLocators


class CatalogPage(BasePage):
    def load_catalog(self, query: str = ""):
        path = f"/books/?q={query}" if query else "/books/"
        return self.open(path)

    def get_book_titles(self):
        self.wait_present((By.ID, "booksContainer"))
        cards = self.driver.find_elements(*CatalogLocators.BOOK_CARDS)
        return [
            (c.find_element(By.CSS_SELECTOR, "h5, .card-title").get_attribute("innerText") or "").strip()
            for c in cards
        ]

    def open_book_by_title(self, partial_title: str):
        for page_num in (1, 2):
            self.open(f"/books/?page={page_num}")
            self.wait_present((By.ID, "booksContainer"))
            cards = self.driver.find_elements(*CatalogLocators.BOOK_CARDS)
            for card in cards:
                card_txt = (card.get_attribute("innerText") or card.text or "").lower()
                if partial_title.lower() in card_txt:
                    link = card.find_element(By.CSS_SELECTOR, "a.btn")
                    href = link.get_attribute("href")
                    self.driver.get(href)
                    self.wait.until(lambda d: "/books/" in d.current_url)
                    return
        raise AssertionError(f"Book '{partial_title}' not found in catalog")

    def click_borrow_first_copy(self):
        btn = self.wait_present(CatalogLocators.BORROW_BTNS)
        self.driver.execute_script("arguments[0].click();", btn)
        confirm = self.wait_clickable(CatalogLocators.CONFIRM_BORROW_BTN)
        self.driver.execute_script("arguments[0].click();", confirm)
        # Wait briefly for fetch('/circulation/borrow/<id>/') POST to complete
        self.wait.until(
            lambda d: d.find_element(*CatalogLocators.CONFIRM_BORROW_BTN).get_attribute("disabled") is None
        )

    def click_reserve(self):
        old_body = self.driver.find_element(By.TAG_NAME, "body")
        btn = self.wait_present(CatalogLocators.RESERVE_BTN)
        self.driver.execute_script("arguments[0].click();", btn)
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        time.sleep(0.2)
