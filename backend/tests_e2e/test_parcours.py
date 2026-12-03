from urllib.parse import urlparse
from selenium.webdriver.common.by import By
from conftest import BASE_URL

def login(driver, email, password):
    driver.get(f"{BASE_URL}/login")
    driver.find_element(By.CSS_SELECTOR, '[data-cy="email"]').clear()
    driver.find_element(By.CSS_SELECTOR, '[data-cy="email"]').send_keys(email)
    driver.find_element(By.CSS_SELECTOR, '[data-cy="password"]').clear()
    driver.find_element(By.CSS_SELECTOR, '[data-cy="password"]').send_keys(password)
    driver.find_element(By.CSS_SELECTOR, '[data-cy="submit"]').click()

def test_visiteur_redirection_login(driver):
    driver.get(f"{BASE_URL}/")
    assert "Corpo Padel" in driver.page_source
    driver.get(f"{BASE_URL}/planning")
    assert "/login" in driver.current_url

def test_login_invalide(driver):
    login(driver, "faux@padel.com", "MauvaisPassword123!")
    error_el = driver.find_element(By.CSS_SELECTOR, '[data-cy="login-error"]')
    assert error_el.is_displayed()

def test_parcours_joueur(driver):
    login(driver, "joueur@padel.com", "Joueur@2025!")
    driver.get(f"{BASE_URL}/matches")
    assert "/matches" in driver.current_url
    driver.get(f"{BASE_URL}/admin")
    path = urlparse(driver.current_url).path
    assert path != "/admin", f"Accès /admin non bloqué (URL: {driver.current_url})"
