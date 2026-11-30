from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from selenium.common.exceptions import (
    NoAlertPresentException,
    NoSuchElementException,
    TimeoutException,
)

BASE_URL = "http://localhost:5173"
ADMIN_URL = f"{BASE_URL}/admin"


#fonction chargée d'initialiser la navigateur (driver) et de créer l'objet d'attente explicite (wait) pour les tests 
def creer_driver(timeout=10):
  #on lance l'instance de Google Chrome 
  #driver sera l'objet principal pour interagir (et controler) le navigateur 
  driver = webdriver.Chrome()
  #o aggrandit la fenetre du navigateur au maximum sinon certains éléments sont masqués 
  driver.maximize_window()
  #en utilisant w   it à la place de time.sleep() on vérifie régulièrement si la condition est vraie et elle s'arrete dès que c'est la cas ou si le temps est écoulé
  wait = WebDriverWait(driver, timeout)
  #on renvoie un tuple avec driver et wait pour les utiliser dans les testsit pour que la fonction qui l'appelle puisse s'en servir pour piloter le navigateur 
  return driver, wait

#déclare une fonction qui automatise la connexion d'un administrateur 
def connexion_admin(driver, wait, email_admin, mdp_admin):
  #on demande au driver d'ouvrir la page 
  driver.get(BASE_URL)

  #on clique sur le bouton "se connecter" pour ouvrir le formulaire de connexion (LoginView.vue)
  bouton_ouvrir_connexion = wait.until(
      EC.element_to_be_clickable((
          By.XPATH,
          "//button[contains(., 'Se connecter')] | //a[contains(., 'Se connecter')]",
      ))
  )
  bouton_ouvrir_connexion.click()

  #on attend que l'élément HTML ayant l'attribut data-cy="email" soit présent dans le DOM de la page et on le stocke dans la variable champ_email
  #EC est l'alias de expected_conditions
  champ_email = wait.until(
      EC.presence_of_element_located((By.CSS_SELECTOR, '[data-cy="email"]'))
  )

  #même principe pour le mdp 
  champ_mdp = wait.until(
      EC.presence_of_element_located(
          (By.CSS_SELECTOR, "[data-cy='password']")
      )
  )

  #même principe pour le bouton de connexion
  bouton_connexion = wait.until(
      EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-cy='submit']"))
  )

  #on vide la champ de l'email dans le cas où il contiendrait déjà du texte 
  champ_email.clear()
  #simule la frappe au clavier de l'adresse email de l'administrateur dans ce champ
  champ_email.send_keys(email_admin)
  #on cide le champ du mdp 
  champ_mdp.clear()
  #on saisit le mdp 
  champ_mdp.send_keys(mdp_admin)
  #on simule le clic sur le bouton de connexion pour soumettre le formulaire de connexion
  bouton_connexion.click()


  #on attend que le bouton de connexion ne soit plus cliquable 
  #(c'est-à-dire que la page est en train de se charger et que l'utilisateur est en cours de connexion)
  #puisque dans LoginView.vue le bouton est désactivé pendant que la requpete de connexion est en cours, 
  #donc attendre qu'il ne soit plus désactivé laisse le temps au traitement de connexion de se lancer/terminer 
  wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[data-cy="submit"][disabled]')))
  driver.get(ADMIN_URL)
  #on attend que la balise <body> de la page chargée soit présente dans le DOM avant de considérer que la page a commencé à se charger 
  wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

def accepter_confirm_si_present(driver, wait):
  try:
    alerte = wait.until(EC.alert_is_present())
    alerte.accept()
  except (TimeoutException, NoAlertPresentException):
    pass