# -*- coding: utf-8 -*-
from selenium.webdriver.common.by import By


class LoginLocators:
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BTN = (By.CSS_SELECTOR, "form button[type='submit']")
    ALERT_MSG = (By.CSS_SELECTOR, ".alert")


class CatalogLocators:
    SEARCH_INPUT = (By.ID, "liveSearchInput")
    CATEGORY_SELECT = (By.ID, "categoryFilter")
    BOOK_CARDS = (By.CSS_SELECTOR, "#booksContainer .card")
    PAGINATION_NAV = (By.CSS_SELECTOR, "ul.pagination")
    BORROW_BTNS = (By.CSS_SELECTOR, ".borrow-btn")
    CONFIRM_BORROW_BTN = (By.ID, "confirmBorrowBtn")
    RESERVE_BTN = (By.CSS_SELECTOR, "form[action*='/circulation/reserve/'] button[type='submit']")
    ALERT_MSG = (By.CSS_SELECTOR, ".alert")


class CirculationLocators:
    LOAN_ROWS = (By.CSS_SELECTOR, "table tbody tr")
    ALERT_MSG = (By.CSS_SELECTOR, ".alert")


class StaffLocators:
    STAT_CARDS = (By.CSS_SELECTOR, ".stat-card")
    ALERT_MSG = (By.CSS_SELECTOR, ".alert")
    BORROWING_LIMIT_INPUT = (By.NAME, "borrowing_limit")
    SUBMIT_BTN = (By.CSS_SELECTOR, "form button[type='submit']")
