from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

def citationSearch(mNcYear, mNcVolume, mNcReport, mNcPage, driver):
    driver.set_window_position(-4000, -4000)
    # driver.minimize_window()
    #Search for case info  //tbody/tr[6]/td/input[3]
    #driver.find_element(By.XPATH, '//tbody/tr[6]/td/input[3]').click()
    driver.find_element(By.XPATH, '//*[@id="txtYear"]').send_keys(mNcYear)
    driver.implicitly_wait(5)
    if not mNcVolume == "":
        driver.find_element(By.XPATH, '//*[@id="txtVolume"]').send_keys(mNcVolume)
        driver.implicitly_wait(5)
    driver.find_element(By.XPATH, '//*[@id="txtReport"]').send_keys(mNcReport)
    driver.implicitly_wait(5)
    driver.find_element(By.XPATH, '//*[@id="txtPage"]').send_keys(mNcPage)
    driver.implicitly_wait(5)
    driver.find_element(By.NAME, 'search').click()
    # driver.implicitly_wait(30)
    
