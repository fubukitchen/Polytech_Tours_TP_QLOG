import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from conftest import BASE_URL

def test_ano_006_calcul_points_victoires(driver):
    """Preuve d'anomalie ANO-006 : chaque victoire doit valoir 3 points (3 * V)."""
    driver.get(f"{BASE_URL}/login")
    driver.find_element(By.CSS_SELECTOR, '[data-cy="email"]').clear()
    driver.find_element(By.CSS_SELECTOR, '[data-cy="email"]').send_keys("joueur@padel.com")
    driver.find_element(By.CSS_SELECTOR, '[data-cy="password"]').clear()
    driver.find_element(By.CSS_SELECTOR, '[data-cy="password"]').send_keys("Joueur@2025!")
    driver.find_element(By.CSS_SELECTOR, '[data-cy="submit"]').click()

    WebDriverWait(driver, 10).until(lambda d: "/login" not in d.current_url)

    driver.get(f"{BASE_URL}/results")
    assert "/results" in driver.current_url

    tables = driver.find_elements(By.CSS_SELECTOR, '[data-cy="rankings-table"]')
    assert len(tables) > 0, (
        f"Tableau rankings-table absent. URL={driver.current_url}, "
        f"Contenu={driver.find_element(By.TAG_NAME, 'body').text[:300]}"
    )

    rows = tables[0].find_elements(By.CSS_SELECTOR, "tbody tr")
    data_rows = []
    for row in rows:
        tds = row.find_elements(By.CSS_SELECTOR, "td")
        if len(tds) >= 7:
            data_rows.append([td.text.strip() for td in tds])

    assert len(data_rows) > 0, (
        f"Aucune ligne de classement dans rankings-table. Texte tableau : {tables[0].text}"
    )

    for cols in data_rows:
        entreprise = cols[1]
        v_match = re.search(r"-?\d+", cols[3])
        p_match = re.search(r"-?\d+", cols[6])
        assert v_match and p_match, f"Colonnes V/Points illisibles sur la ligne : {cols}"

        victoires = int(v_match.group())
        points = int(p_match.group())
        attendu = 3 * victoires

        assert points == attendu, (
            f"ANO-006 ({entreprise}) : V={victoires}, "
            f"Points obtenus={points}, Points attendus={attendu}"
        )
