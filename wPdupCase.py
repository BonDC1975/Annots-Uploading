from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
import unicodedata
import re
import time

def normalize(text):
    if not isinstance(text, str):
        text = str(text)
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode()
    text = text.replace('\xa0', ' ')
    text = re.sub(r'\s+', ' ', text)
    return text.lower().strip()

def clean_legislation_name(text):
    text = normalize(text)
    text = re.sub(r'\s*\(.*?\)', '', text)  # Remove anything in parentheses
    return text.strip()

def wPdupCase(driver, wPData):
    driver.set_window_position(-4000, -4000)
    # driver.minimize_window()
    wProw = 0
    #If table result is shown, proceed
    tableID = driver.find_element(By.XPATH, '//*[@id="WordPhrase"]/table/tbody/tr/td/div[2]/table')
    #Get length of rows for the words & phrases table for range
    time.sleep(2)
    tableRowLen = len(tableID.find_elements(By.TAG_NAME, "tr"))
    #Add the words & phrases manually via maintenance button
    if tableRowLen == 1:
        driver.find_element(By.XPATH, '//*[@id="chkAllowMaintenance"]').click()
        driver.find_element(By.XPATH, '//*[@id="txtWord"]').send_keys(wPData)
        driver.find_element(By.XPATH, '//*[@id="btnAddWord"]').click()
        driver.implicitly_wait(10)
        alertPop = Alert(driver)
        alertPop.accept()
    driver.implicitly_wait(10)
    #If table result is shown, proceed
    tableID = driver.find_element(By.XPATH, '//*[@id="WordPhrase"]/table/tbody/tr/td/div[2]/table')
    time.sleep(2)
    tableRowLen = len(tableID.find_elements(By.TAG_NAME, "tr"))
    try:
        for row in range(2,tableRowLen+1):
            tableRow = tableID.find_element(By.XPATH, '//*[@id="WordPhrase"]/table/tbody/tr/td/div[2]/table/tbody/tr[' + str(row) + ']/td[2]')
            #Get row that matches the words & phrases
            if clean_legislation_name(tableRow.text.lower()) == clean_legislation_name(wPData.lower()):
                wProw = row
                break
            else:
                driver.find_element(By.XPATH, '//*[@id="chkAllowMaintenance"]').click()
                time.sleep(2)
                driver.find_element(By.XPATH, '//*[@id="txtWord"]').send_keys(wPData)
                driver.find_element(By.XPATH, '//*[@id="btnAddWord"]').click()
                driver.implicitly_wait(10)
                alertPop = Alert(driver)
                alertPop.accept()

                driver.refresh()
                tableID = driver.find_element(By.XPATH, '//*[@id="WordPhrase"]/table/tbody/tr/td/div[2]/table')
                tableRowLen = len(tableID.find_elements(By.TAG_NAME, "tr"))

                for row in range(2,tableRowLen+1):
                    tableRow = tableID.find_element(By.XPATH, '//*[@id="WordPhrase"]/table/tbody/tr/td/div[2]/table/tbody/tr[' + str(row) + ']/td[2]')
                    #Get row that matches the words & phrases
                    if clean_legislation_name(tableRow.text.lower()) == clean_legislation_name(wPData.lower()):
                        wProw = row
                        break

        driver.implicitly_wait(10)
        #Select words & phrases and click ok to go back to main page
        if tableID.is_displayed() == True:
            tableID.find_element(By.XPATH, '//*[@id="WordPhrase"]/table/tbody/tr/td/div[2]/table/tbody/tr[' + str(wProw) + ']/td[1]').click()
            time.sleep(2)
            driver.find_element(By.XPATH, '//*[@id="btnOK"]').click()
    except Exception as e:
        print(f'wPdupCase Error: {e}')