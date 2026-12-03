#import des differents modules pour realiser les tests
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class TestPlanificationMatch(unittest.TestCase):

    #definition de la fonction d'initialisation
    def setUp(self):
        #Initialisation du navigateur (ici nous avons choisi chrome)
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)
        
        #url de l'application locale
        self.driver.get("http://localhost:5173")

        #On cliquer sur le bouton "Se connecter" de la page d'accueil
        btn_connexion = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Se connecter') or contains(text(), 'connecter')] | //button[contains(text(), 'Se connecter')]")))
        btn_connexion.click()
        
        #Dans cette classe, tous les tests sont a realises en tant qu'admin
        email_input = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email']")))
        email_input.send_keys("admin@padel.com")
        password_input = self.driver.find_element(By.CSS_SELECTOR, "input[type='password']")
        password_input.send_keys("Admin@2025!")
        
        #Ici on clique sur le bouton pour se connecter 
        submit_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        submit_button.click()
        
        #On attend de retourner sur la page d'accueil
        self.wait.until(EC.url_contains("/"))

    def creer_match(self):
        #Cette fonction permet de se réaliser les 2 étapes pour se rendre dans la création d'un match en partant de la page d'accueil

        #On Clique sur "Matchs" dans le navbar
        matchs = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Matchs' or contains(@href, 'match')]")))
        matchs.click()
        
        #On clique sur "Nouveau match"
        btn_nouveau = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Nouveau match')]")))
        btn_nouveau.click()

    def test_PM_AUTO_08(self):
        #Ici on test si la creation d'un match avec un numero de piste invalide est possible

        #On va dans la page pour créer un match
        self.creer_match()

        time.sleep(1)

        #On remplie les informations du match
        date_match = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-cy='m-date']")))
        date_match.send_keys("2027-01-25")
        
        time.sleep(1)

        heure_match = self.driver.find_element(By.CSS_SELECTOR, "[data-cy='m-time']")
        heure_match.send_keys("17:00")

        time.sleep(1)

        num_piste = self.driver.find_element(By.CSS_SELECTOR, "[data-cy='m-court']")
        num_piste.clear()
        num_piste.send_keys("11")

        time.sleep(1)

        #On crée le match
        self.driver.find_element(By.XPATH, "//button[text()='Créer le match']").click()

        time.sleep(2)
        
        #Verification qu'un message d'erreur s'affiche
        error_message = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "error-message")))
        
        self.assertTrue(error_message.is_displayed())

    def test_PM_AUTO_07(self):
        #Ici on test si la creation de deux matchs ayant des prérequis similaire est possible

        ###################
        # --- 1er match ---
        ###################

        #On va dans la page pour créer un match
        self.creer_match()

        time.sleep(1)

        #On remplie les informations du match
        date_match = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-cy='m-date']")))
        self.driver.execute_script("arguments[0].value = '2027-01-25';" "arguments[0].dispatchEvent(new Event('input'));" "arguments[0].dispatchEvent(new Event('change'));", date_match)
        
        time.sleep(1)

        heure_match = self.driver.find_element(By.CSS_SELECTOR, "[data-cy='m-time']")
        heure_match.send_keys("17:00")

        time.sleep(1)

        num_piste = self.driver.find_element(By.CSS_SELECTOR, "[data-cy='m-court']")
        num_piste.clear()
        num_piste.send_keys("1")

        time.sleep(1)

        #choix de la première équipe
        team1_select = self.driver.find_element(By.CSS_SELECTOR, "[data-cy='m-team1']")
        for option in team1_select.find_elements(By.TAG_NAME, "option"):
            if "Tech Corp" in option.text:
                option.click()
                break
                
        #choix de la deuxième équipe
        team2_select = self.driver.find_element(By.CSS_SELECTOR, "[data-cy='m-team2']")
        for option in team2_select.find_elements(By.TAG_NAME, "option"):
            if "DataFlow" in option.text:
                option.click()
                break

        time.sleep(1)

        #On crée le match
        self.driver.find_element(By.XPATH, "//button[text()='Créer le match']").click()

        time.sleep(1)

        ###################
        # --- 2eme match ---
        ###################

        #On va dans la page pour créer un match
        self.creer_match()

        time.sleep(1)

        #On remplie les informations du match
        date_match = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-cy='m-date']")))
        self.driver.execute_script("arguments[0].value = '2027-01-25';" "arguments[0].dispatchEvent(new Event('input'));" "arguments[0].dispatchEvent(new Event('change'));", date_match)
        
        time.sleep(1)

        heure_match = self.driver.find_element(By.CSS_SELECTOR, "[data-cy='m-time']")
        heure_match.send_keys("17:00")

        time.sleep(1)

        num_piste = self.driver.find_element(By.CSS_SELECTOR, "[data-cy='m-court']")
        num_piste.clear()
        num_piste.send_keys("1")

        time.sleep(1)

        #choix de la première équipe
        team1_select = self.driver.find_element(By.CSS_SELECTOR, "[data-cy='m-team1']")
        for option in team1_select.find_elements(By.TAG_NAME, "option"):
            if "Tech Corp" in option.text:
                option.click()
                break
                
        #choix de la deuxième équipe
        team2_select = self.driver.find_element(By.CSS_SELECTOR, "[data-cy='m-team2']")
        for option in team2_select.find_elements(By.TAG_NAME, "option"):
            if "DataFlow" in option.text:
                option.click()
                break

        time.sleep(1)

        #On crée le match
        self.driver.find_element(By.XPATH, "//button[text()='Créer le match']").click()

        time.sleep(2)
        
        #Verification qu'un message d'erreur s'affiche
        error_message = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "error-message")))
        
        self.assertTrue(error_message.is_displayed())

if __name__ == "__main__":
    unittest.main()


#commande à executer pour lancer les tests (être placé dans le fichier backend) : 
#python -m unittest tests/test_plannification_match.py