# from webdriver_manager.chrome import ChromeDriverManager
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.chrome.options import Options

# from webdriver_manager.microsoft import EdgeChromiumDriverManager
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService
# from selenium.webdriver.edge.service import Service
# from selenium.webdriver.edge.options import Options

def create_edge_driver(headless=False):
    edge_options = Options()
    if headless:
        edge_options.add_argument("--headless")  # Enable headless mode
        edge_options.add_argument("--disable-gpu")  # Disable GPU for better compatibility
    #edge_options.add_argument("--window-size=1920,1080")  # Set a default window size
    edge_options.add_argument("--disable-extensions")
    edge_options.add_argument("--no-sandbox")
    edge_options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Edge(options=edge_options)
    return driver


def session():
    os.environ["SE_DRIVER_MIRROR_URL"] = "https://msedgedriver.microsoft.com"
    # edge_options = Options()
    # chrome_service = ChromeService()
    # chrome_options = Options()
    #service = Service(EdgeChromiumDriverManager().install())options = Options()
    # edge_options.set_capability("unhandledPromptBehavior", "accept")
    # driver = webdriver.Edge(service=Service(EdgeChromiumDriverManager().install()), options=edge_options)
    # driver = webdriver.Chrome(service=chrome_service, options=chrome_options)
    # edge_options = Options()
    # edge_options.add_argument("--headless")  # Enable headless mode
    # edge_options.add_argument("--disable-gpu")  # Disable GPU for better compatibility
    #edge_options.add_argument("--window-size=1920,1080")  # Set a default window size
    # edge_options.add_argument("--disable-extensions")
    # edge_options.add_argument("--no-sandbox")
    # edge_options.add_argument("--disable-dev-shm-usage")
    # driver = webdriver.Edge(options=edge_options)
    driver = webdriver.Edge()
    driver.set_window_position(-4000, -4000)


    #options = Options()
    #Chrome driver installation
    #driver = webdriver.Chrome(options=options)

    return driver