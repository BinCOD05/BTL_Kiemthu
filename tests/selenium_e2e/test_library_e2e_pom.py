# -*- coding: utf-8 -*-
"""
Selenium WebDriver 4 + pytest Page Object Model (POM) E2E Suite
System Under Test: Online Library Management System (DT02 - Nhom N05)
"""
import os
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .pages.login_page import LoginPage
from .pages.catalog_page import CatalogPage
from .pages.circulation_page import CirculationPage
from .pages.staff_page import StaffPage

BASE_URL = os.environ.get("SUT_BASE_URL", "http://127.0.0.1:8000")


# ============================================================================
# 1. SMOKE, AUTHENTICATION & RBAC
# ============================================================================

def test_tc01_homepage_and_guest_redirect(driver):
    page = LoginPage(driver, BASE_URL)
    page.open("/")
    assert "Online Library" in driver.title
    page.open("/books/")
    WebDriverWait(driver, 10).until(EC.url_contains("/login/"))
    assert "/login/" in driver.current_url


def test_tc02_login_valid_librarian_redirects_staff_dashboard(driver):
    login_page = LoginPage(driver, BASE_URL)
    login_page.login("thuthu", "ThuThu@12345")
    WebDriverWait(driver, 10).until(EC.url_contains("/staff-dashboard/"))
    assert "Staff Dashboard" in driver.title


def test_tc03_login_valid_reader_redirects_reader_dashboard(driver):
    login_page = LoginPage(driver, BASE_URL)
    login_page.login("docgia01", "DocGia@12345")
    WebDriverWait(driver, 10).until(EC.url_contains("/dashboard/"))
    assert "Reader Dashboard" in driver.title


def test_tc04_login_invalid_credentials_rejected(driver):
    login_page = LoginPage(driver, BASE_URL)
    login_page.login("docgia01", "WrongPass@999", expect_success=False)
    alert = login_page.get_alert_text()
    assert "Invalid username or password" in alert
    assert "/login/" in driver.current_url


def test_tc05_rbac_reader_blocked_from_staff_pages(driver):
    login_page = LoginPage(driver, BASE_URL)
    login_page.login("docgia01", "DocGia@12345")
    WebDriverWait(driver, 10).until(EC.url_contains("/dashboard/"))
    login_page.open("/books/manage/")
    body = login_page.page_text()
    assert "Manage Books" not in driver.title or "permission" in body.lower() or "/books/manage/" not in driver.current_url


# ============================================================================
# 2. CATALOG SEARCH & PAGINATION UI
# ============================================================================

def test_tc06_catalog_search_by_keyword_and_empty_result(driver):
    LoginPage(driver, BASE_URL).login("docgia01", "DocGia@12345")
    catalog = CatalogPage(driver, BASE_URL)
    catalog.load_catalog("Clean")
    titles = catalog.get_book_titles()
    assert any("Clean Code" in t for t in titles)

    catalog.load_catalog("NonExistentBookXYZ999")
    assert "No books found" in catalog.page_text()


@pytest.mark.bug_evidence("BUG-08_Books_Pagination_Raw_Template_Tag")
def test_tc07_catalog_pagination_renders_clean_html_without_raw_tags(driver):
    LoginPage(driver, BASE_URL).login("docgia01", "DocGia@12345")
    catalog = CatalogPage(driver, BASE_URL)
    catalog.load_catalog()
    nav = catalog.wait_visible((By.CSS_SELECTOR, "ul.pagination"))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", nav)
    body_text = catalog.page_text()
    assert "{% elif" not in body_text, "Raw Django template tag rendered visibly in /books/ pagination!"


# ============================================================================
# 3. BORROWING, BORROWING LIMIT BOUNDARY & UNPAID FINE BLOCK
# ============================================================================

def test_tc08_borrow_available_book_updates_my_books(driver):
    LoginPage(driver, BASE_URL).login("docgia01", "DocGia@12345")
    catalog = CatalogPage(driver, BASE_URL)
    catalog.open_book_by_title("Agile Testing Condensed")
    catalog.click_borrow_first_copy()

    circ = CirculationPage(driver, BASE_URL)
    WebDriverWait(driver, 10).until(
        lambda d: any("Agile Testing Condensed" in " ".join(r) for r in circ.get_loan_rows_data())
    )
    rows = circ.get_loan_rows_data()
    assert any("Agile Testing Condensed" in r[0] and "Active" in r[3] for r in rows)


def test_tc09_borrow_blocked_when_unpaid_fines_exist(driver):
    # docgia03 has unpaid fine of 25.00
    LoginPage(driver, BASE_URL).login("docgia03", "DocGia@12345")
    catalog = CatalogPage(driver, BASE_URL)
    catalog.open_book_by_title("Agile Testing Condensed")
    catalog.click_borrow_first_copy()

    circ = CirculationPage(driver, BASE_URL)
    rows = circ.get_loan_rows_data()
    active_titles = [r[0] for r in rows if "Active" in r[3]]
    assert "Agile Testing Condensed" not in active_titles


def test_tc10_borrow_enforces_reader_borrowing_limit_boundary(driver):
    # docgia01 has limit=3 and already holds 1 active loan ("Clean Code").
    # Borrowing book #2 and #3 must succeed; book #4 must be blocked.
    LoginPage(driver, BASE_URL).login("docgia01", "DocGia@12345")
    catalog = CatalogPage(driver, BASE_URL)
    circ = CirculationPage(driver, BASE_URL)

    for btitle in ["Agile Testing Condensed", "Clean Architecture"]:
        catalog.open_book_by_title(btitle)
        catalog.click_borrow_first_copy()
        WebDriverWait(driver, 10).until(
            lambda d, t=btitle: any(t in r[0] for r in circ.get_loan_rows_data())
        )

    # Attempt 4th borrow (exceeds limit=3)
    catalog.open_book_by_title("Computer Networks")
    catalog.click_borrow_first_copy()
    rows = circ.get_loan_rows_data()
    active_rows = [r for r in rows if "Active" in r[3]]
    assert len(active_rows) == 3
    assert not any("Computer Networks" in r[0] for r in active_rows)


# ============================================================================
# 4. RETURN, OVERDUE FINE CALCULATION & FINE PAYMENT
# ============================================================================

def test_tc11_return_on_time_book_no_fine(driver):
    LoginPage(driver, BASE_URL).login("docgia01", "DocGia@12345")
    catalog = CatalogPage(driver, BASE_URL)
    catalog.open_book_by_title("Agile Testing Condensed")
    catalog.click_borrow_first_copy()

    circ = CirculationPage(driver, BASE_URL)
    WebDriverWait(driver, 10).until(
        lambda d: any("Agile Testing Condensed" in r[0] for r in circ.get_loan_rows_data())
    )
    circ.click_return_for_book("Agile Testing Condensed")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert")))
    assert "Book returned successfully" in circ.page_text()


def test_tc12_return_overdue_book_calculates_exact_fine(driver):
    # docgia02 holds 4-day overdue loan on "Designing Data-Intensive Applications" -> 4 * 5.00 = 20.00
    LoginPage(driver, BASE_URL).login("docgia02", "DocGia@12345")
    circ = CirculationPage(driver, BASE_URL)
    circ.click_return_for_book("Designing Data-Intensive Applications")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert")))
    body = circ.page_text()
    assert "20.00" in body


def test_tc13_pay_unpaid_fine_clears_reader_debt(driver):
    LoginPage(driver, BASE_URL).login("docgia03", "DocGia@12345")
    page = CirculationPage(driver, BASE_URL)
    page.open("/fines/")
    pay_links = driver.find_elements(By.CSS_SELECTOR, "a[href*='/circulation/pay-fine/'], form[action*='/circulation/pay-fine/'] button")
    assert len(pay_links) >= 1
    href = pay_links[0].get_attribute("href")
    if href:
        driver.get(href)
    else:
        pay_links[0].click()
    submit_btn = page.wait_clickable((By.CSS_SELECTOR, "form button[type='submit']"))
    submit_btn.click()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert")))
    assert "Fine paid successfully" in page.page_text()


# ============================================================================
# 5. RENEWAL RULES (MAX_RENEWS, PENDING RESERVATION, OVERDUE BLOCK)
# ============================================================================

@pytest.mark.bug_evidence("BUG-01_Renew_Allowed_When_Reserved_By_Another_Reader")
def test_tc14_renew_blocked_when_another_reader_has_pending_reservation(driver):
    # docgia01 holds "Clean Code", while docgia03 has a Pending Reservation on "Clean Code"
    LoginPage(driver, BASE_URL).login("docgia01", "DocGia@12345")
    circ = CirculationPage(driver, BASE_URL)
    circ.click_renew_for_book("Clean Code")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert")))
    body = circ.page_text()
    assert "Book renewed successfully" not in body, "System allowed renewal even though another reader reserved this book!"


@pytest.mark.bug_evidence("BUG-02_Renew_Exceeds_Max_Renews_Limit")
def test_tc15_renew_enforces_max_renews_limit_of_2(driver):
    LoginPage(driver, BASE_URL).login("docgia01", "DocGia@12345")
    catalog = CatalogPage(driver, BASE_URL)
    catalog.open_book_by_title("Agile Testing Condensed")
    catalog.click_borrow_first_copy()

    circ = CirculationPage(driver, BASE_URL)
    WebDriverWait(driver, 10).until(
        lambda d: any("Agile Testing Condensed" in r[0] for r in circ.get_loan_rows_data())
    )
    # 1st and 2nd renewals should succeed
    for _ in range(2):
        circ.click_renew_for_book("Agile Testing Condensed")
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert")))
        assert "Book renewed successfully" in circ.page_text()

    # 3rd renewal MUST be rejected (MAX_RENEWS = 2)
    circ.click_renew_for_book("Agile Testing Condensed")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert")))
    assert "Book renewed successfully" not in circ.page_text(), "System allowed 3rd renewal beyond MAX_RENEWS=2!"


@pytest.mark.bug_evidence("BUG-03_Overdue_Loan_Renewed_Without_Fine")
def test_tc16_renew_blocked_for_overdue_loan(driver):
    # docgia02 holds 4-day Overdue loan on "Designing Data-Intensive Applications"
    LoginPage(driver, BASE_URL).login("docgia02", "DocGia@12345")
    circ = CirculationPage(driver, BASE_URL)
    circ.click_renew_for_book("Designing Data-Intensive Applications")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert")))
    body = circ.page_text()
    assert "Book renewed successfully" not in body, "Overdue loan was renewed and flipped to Active without fine!"


# ============================================================================
# 6. RESERVATION RULES & STAFF MANAGEMENT / DASHBOARD
# ============================================================================

@pytest.mark.bug_evidence("BUG-04_Borrower_Reserves_Own_Active_Book")
def test_tc17_reserve_blocked_when_user_already_borrows_same_book(driver):
    # docgia01 currently holds the sole copy of "Clean Code" (available_copies = 0)
    LoginPage(driver, BASE_URL).login("docgia01", "DocGia@12345")
    catalog = CatalogPage(driver, BASE_URL)
    catalog.open_book_by_title("Clean Code: A Handbook")
    catalog.click_reserve()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert")))
    body = catalog.page_text()
    assert "Successfully reserved" not in body, "Reader was allowed to reserve the exact book they are currently borrowing!"


@pytest.mark.bug_evidence("BUG-06_Staff_Dashboard_Overdue_Count_Zero")
def test_tc18_staff_dashboard_counts_overdue_status_loans(driver):
    LoginPage(driver, BASE_URL).login("thuthu", "ThuThu@12345")
    staff = StaffPage(driver, BASE_URL)
    metrics = staff.get_stat_metrics()
    overdue_val = int(metrics.get("Overdue Books", "0"))
    assert overdue_val >= 1, f"Expected Overdue Books >= 1 on Staff Dashboard, got {overdue_val}"


@pytest.mark.bug_evidence("BUG-07_Edit_Reader_Negative_Borrowing_Limit")
def test_tc19_staff_edit_reader_rejects_non_positive_borrowing_limit(driver):
    LoginPage(driver, BASE_URL).login("thuthu", "ThuThu@12345")
    staff = StaffPage(driver, BASE_URL)
    staff.open("/readers/")
    edit_link = staff.wait_clickable((By.CSS_SELECTOR, "a[href*='/edit/']"))
    href = edit_link.get_attribute("href")
    reader_id = int([seg for seg in href.split("/") if seg.isdigit()][0])

    staff.submit_edit_reader_limit(reader_id, "-5")
    staff.open(f"/readers/{reader_id}/")
    assert "-5" not in staff.page_text(), "Server accepted negative borrowing_limit = -5!"


def test_tc20_reserve_unavailable_book_and_cancel_reservation(driver):
    # docgia01 reserves "Designing Data-Intensive Applications" (currently held by docgia02)
    LoginPage(driver, BASE_URL).login("docgia01", "DocGia@12345")
    catalog = CatalogPage(driver, BASE_URL)
    catalog.open_book_by_title("Designing Data-Intensive Applications")
    catalog.click_reserve()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert")))
    assert "Successfully reserved" in catalog.page_text()

    catalog.open("/dashboard/")
    cancel_btns = driver.find_elements(By.CSS_SELECTOR, "form[action*='/cancel/'] button")
    assert len(cancel_btns) >= 1
    btn = cancel_btns[0]
    driver.execute_script("window.confirm = () => true; arguments[0].click();", btn)
    WebDriverWait(driver, 10).until(EC.staleness_of(btn))
    WebDriverWait(driver, 10).until(lambda d: "no active reservations" in catalog.page_text().lower())
    assert "no active reservations" in catalog.page_text().lower()
