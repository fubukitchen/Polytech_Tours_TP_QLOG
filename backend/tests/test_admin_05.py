from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium_admin_utils import connexion_admin, creer_driver


#CREATION D'UNE POULE AVEC 5 EQUIPES : test_admin_05
def test_admin_05():
  driver, wait = creer_driver(timeout=10)

  try:
    connexion_admin(driver, wait, "admin@padel.com", "Admin@2025!")

    #on se rend dans la section Poules
    wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-cy="tab-pools"]'))
    ).click()

    #entrer le nom de la poule
    champ_nom = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, '[data-cy="pool-name"]')
        )
    )
    champ_nom.clear()
    champ_nom.send_keys("Poule Test 5 Equipes")

    #Sélectionner 5 équipes dans le <select multiple data-cy="pool-teams">
    select_el = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, '[data-cy="pool-teams"]')
        )
    )
    select_equipes = Select(select_el)
    select_equipes.deselect_all()

    options_equipes = select_equipes.options
    assert (
        len(options_equipes) >= 5
    ), f"Pas assez d'équipes disponibles ({len(options_equipes)})"

    for i in range(5):
      select_equipes.select_by_index(i)

    #Cliquer sur 'Créer la poule'
    driver.find_element(By.CSS_SELECTOR, '[data-cy="pool-submit"]').click()

    #vérification du message d'erreur dans [data-cy="admin-error"]
    message_erreur = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, '[data-cy="admin-error"]')
        )
    )
    assert "Une poule doit contenir exactement 6 équipes" in message_erreur.text
    print("ADMIN_05 OK - Message affiché :", message_erreur.text)

  finally:
    driver.quit()


if __name__ == "__main__":
  test_admin_05()