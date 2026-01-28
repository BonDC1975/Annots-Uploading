from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By
import logging

def wPtableDupCase(driver, wPData, contextFinal):
    driver.set_window_position(-4000, -4000)
    # driver.minimize_window()
    dupData = ""
    try:
        tableID = driver.find_element(By.XPATH, '//*[@id="wordsTableTbl"]')
        #Get length of rows for the w&p table for range
        tableRowLen = len(tableID.find_elements(By.TAG_NAME, "tr")) + 1
        for row in range(2, tableRowLen):
            tableRow = tableID.find_element(By.XPATH, '//*[@id="wordsTableTbl"]/tbody/tr[' + str(row) + ']/td[1]')
            #Get each words in each row and compare to input data
            if wPData.lower() == tableRow.text.lower():
                #print(wPData, tableRow.text)
                #Check next the context if the same with input data
                tableContext = tableID.find_element(By.XPATH, '//*[@id="wordsTableTbl"]/tbody/tr[' + str(row) + ']/td[2]')
                if contextFinal.lower() == tableContext.text.lower():
                    logging.info('words and phrases already added, skipping to next...')
                    #print(f'⚠️  Words and Phrases "{str(wPData)}" already added, skipping to next...')
                    dupData = "duplicate"
    except Exception as e:
        print(f'Exception inside: wPtableDupCase\n{str(e)}')
    
    return dupData