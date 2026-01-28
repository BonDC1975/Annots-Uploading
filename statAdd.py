from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.alert import Alert

def statAdd(driver, legsData, stateData, Leg_ID, errorBody, mNc):
    caseAffectedRow = 2
    try:
        driver.find_element(By.XPATH, '//*[@id="chkAllowMaintenance"]').click()
        driver.find_element(By.XPATH, '//*[@id="txtLegId"]').send_keys(Leg_ID)
        driver.find_element(By.XPATH, '//*[@id="txtName"]').send_keys(legsData)
        if not stateData in ["", "Non", None]:
            driver.find_element(By.XPATH, '//*[@id="txtState"]').send_keys(stateData)
        driver.find_element(By.XPATH, '//*[@id="btnAddStatute"]').click()
        alertPop = Alert(driver)
        time.sleep(2)
        alertPop.accept()
        time.sleep(5)
        secondAlert = Alert(driver)
        secondAlert.accept()
    except Exception as e:
        errorBody += "statAdd: " + str(mNc) + ": " + str(legsData) + "<br>"
        
    return errorBody, caseAffectedRow