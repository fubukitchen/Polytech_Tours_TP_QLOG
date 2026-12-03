import pytest
from selenium import webdriver
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions

BASE_URL = "http://localhost:5173"

@pytest.fixture
def driver():
    try:
        options = EdgeOptions()
        options.add_argument("--start-maximized")
        drv = webdriver.Edge(options=options)
    except Exception:
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        drv = webdriver.Chrome(options=options)

    drv.implicitly_wait(8)
    yield drv
    drv.quit()
