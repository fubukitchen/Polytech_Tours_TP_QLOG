from selenium.common.exceptions import (
    NoAlertPresentException,
    NoSuchElementException,
    TimeoutException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium_admin_utils import connexion_admin, creer_driver, accepter_confirm_si_present



#CRUD D'UN JOUEUR : test_admin_01
def test_admin_01():
  driver, wait = creer_driver(timeout=10)

  prenom = "Djamina"
  nom = "Rahhou"
  entreprise = "SNCF"
  licence = "L156789"
  email = "djamina@gmail.com"

  try:
    connexion_admin(driver, wait, "admin@padel.com", "Admin@2025!")
    assert "/admin" in driver.current_url

    #on s'assure d'être sur l'onglet Joueurs
    wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-cy="tab-players"]'))
    ).click()

    #CRÉATION : saisit des 5 champs puis cliquer sur Ajouter
    wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, '[data-cy="p-first"]'))
    ).send_keys(prenom)
    driver.find_element(By.CSS_SELECTOR, '[data-cy="p-last"]').send_keys(nom)
    driver.find_element(By.CSS_SELECTOR, '[data-cy="p-company"]').send_keys(
        entreprise
    )
    driver.find_element(By.CSS_SELECTOR, '[data-cy="p-license"]').send_keys(
        licence
    )
    driver.find_element(By.CSS_SELECTOR, '[data-cy="p-email"]').send_keys(email)
    driver.find_element(By.CSS_SELECTOR, '[data-cy="p-submit"]').click()

    #LECTURE : vérification que la ligne du joueur apparaîsse dans players-table
    ligne_joueur = wait.until(
        EC.presence_of_element_located((
            By.XPATH,
            f"//table[@data-cy='players-table']//tbody//tr[contains(., '{prenom} {nom}') and contains(., '{licence}')]",
        ))
    )
    assert entreprise in ligne_joueur.text
    print("ADMIN_01 - Création et lecture OK :", ligne_joueur.text)

    try:
      #MODIFICATION : vérifier la présence d'un bouton Modifier sur la ligne du joueur
      try:
        bouton_modifier = ligne_joueur.find_element(
            By.XPATH,
            ".//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZÉÈÊÀ', 'abcdefghijklmnopqrstuvwxyzeeeà'), 'modifier')]",
        )
        bouton_modifier.click()
        print("ADMIN_01 - Bouton Modifier trouvé et cliqué")
      except NoSuchElementException:
        print(
            "ADMIN_01 - Bouton 'Modifier' absent pour le joueur dans AdminView.vue."
        )
        assert False, "Bouton 'Modifier' absent pour un joueur"

    finally:
      #SUPPRESSION (nettoyage même si la vérification Modifier échoue)
      bouton_supprimer = ligne_joueur.find_element(
          By.XPATH, ".//button[contains(., 'Supprimer')]"
      )
      bouton_supprimer.click()
      accepter_confirm_si_present(driver, wait)

      try:
        wait.until(
            EC.invisibility_of_element_located((
                By.XPATH,
                f"//table[@data-cy='players-table']//tbody//tr[contains(., '{licence}')]",
            ))
        )
        print("ADMIN_01 - Suppression OK")
      except TimeoutException:
        erreur = driver.find_elements(
            By.CSS_SELECTOR, '[data-cy="admin-error"]'
        )
        msg = erreur[0].text if erreur else "Joueur toujours présent"
        print("ADMIN_01 - Suppression non effectuée :", msg)

  finally:
    driver.quit()


if __name__ == "__main__":
  test_admin_01()