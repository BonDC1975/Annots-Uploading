from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By
import logging

def dupCase(driver, caseResultID, treat):
    driver.set_window_position(-4000, -4000)
    # driver.minimize_window()
    #If alert text states case is already added, check the treatment for any changes
    tableID = driver.find_element(By.XPATH, '//*[@id="annotTableTbl"]')
    #Get length of rows for the cases table for range
    tableRowLen = len(tableID.find_elements(By.TAG_NAME, "tr")) + 1
    for row in range(2, tableRowLen):
        tableRow = tableID.find_element(By.XPATH, '//*[@id="annotTableTbl"]/tbody/tr[' + str(row) + ']/td[2]')
        #Get each case id in each row and compare to input data
        tableRowID = tableRow.text
        if caseResultID == tableRowID:
            #If the same, check treatment if needs to be modified
            tableID.find_element(By.XPATH, '//*[@id="annotTableTbl"]/tbody/tr[' + str(row) + ']').click()
            # driver.minimize_window()
            driver.implicitly_wait(10)
            tableRowRef = tableID.find_element(By.XPATH, '//*[@id="annotTableTbl"]/tbody/tr[' + str(row) + ']/td[1]').text
            if tableRowRef != treat:
                logging.warning("Case has changes in treatment, modifying...")
                print("⏳ Case has changes in treatment, modifying...")
                #If treatment needs to be modified, clear treatment then input new treatment and click modify button
                driver.find_element(By.XPATH, '//*[@id="txtAnnot"]').clear()
                driver.find_element(By.XPATH, '//*[@id="txtAnnot"]').send_keys(treat)
                driver.find_element(By.XPATH, '//*[@id="btnModifyAnnotCase"]').click()
                driver.implicitly_wait(10)
                alertPop = Alert(driver)
                alertPop.accept()
                driver.implicitly_wait(5)
                alertTwice = Alert(driver)
                alertTwice.accept()
                print("✅ Done modifying...")