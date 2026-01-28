from annotsSplit import annotsSplit
from citationSearch import citationSearch
from selenium.webdriver.common.by import By
from handlerPage import handlerPage
from selenium.webdriver.common.alert import Alert
import logging
from selenium.common.exceptions import NoSuchElementException
import time

def caseDataSplit(driver, mainPage, mNc, treat, errorBody, mainMnc, missingExcel, excel, case_cite):
    # driver.set_window_position(-4000, -4000)
    # driver.minimize_window()
    #Select sub handles for browser switching
    casePage = handlerPage(driver, mainPage)
    alertText = ""
    caseResultID = ""
    limitCounter = 5
    loopCounter = 0
    caseFound = False
    #Split the mnc data to year, reporter, page
    logging.info("processing " + mNc + "...")
    print("⏳ processing " + mNc + "...")
    mNcYear, mNcVolume, mNcReport, mNcPage = annotsSplit(mNc)
    #Switch to browser that popped out
    
    driver.switch_to.window(casePage)
    # driver.minimize_window()
    try:
        #driver.minimize_window()
        if driver.find_element(By.XPATH, '/html/body/form/table[2]').is_displayed() == True:
            #Search for the mnc data that was already split
            citationSearch(mNcYear, mNcVolume, mNcReport, mNcPage, driver)
            while loopCounter < limitCounter:
                if driver.find_element(By.XPATH, '//*[@id="tblSearchResult"]').is_displayed() == True:
                    #Select the result and click the OK button to return to the main page
                    caseResultID = driver.find_element(By.XPATH, '//*[@id="tblSearchResult"]/tbody/tr/td[1]').text
                    driver.find_element(By.XPATH, '//*[@id="tblSearchResult"]/tbody/tr').click()
                    driver.find_element(By.XPATH, '//*[@id="btnOK"]').click()
                    caseFound = True
                    break
                else:
                    loopCounter +=1
            else:
                driver.close()
        else:
            print("❌ Case: " + str(mNc) + "has no WebTool entry, skipping to next...")
        #Switch to main page and continue flow
        driver.switch_to.window(mainPage)
        # driver.minimize_window()
        driver.implicitly_wait(10)
        if caseFound == True:
            #Input treatment and click add button to finish
            driver.find_element(By.XPATH, '//*[@id="txtAnnot"]').send_keys(treat)
            time.sleep(2)
            driver.find_element(By.XPATH, '//*[@id="btnAddAnnotCase"]').click()
            #Get alert text for output variable
            alertPop = Alert(driver)
            alertText = alertPop.text
            alertPop.accept()
        else:
            driver.close()
    except (NoSuchElementException, Exception) as errors:
        logging.warning(errors)
        logging.warning(f"file: caseDataSplit; error: {str(mNc)} case has no WebTool Entry, skipping to next...")
        print(f"⚠️  file: caseDataSplit; error: {str(mNc)} case has no WebTool Entry, skipping to next...")
        #If any input data errors, store in errorbody for logs
        errorBody += str(mainMnc) + ": Missing Case: "+ case_cite + ": " + str(mNc) + ", Treatment: " + str(treat) + " - No WebTool Entry. <br>"
        missingExcel.append(excel)
        #Close sub-window and switch back to main page
        print("skipping to next case...")
        driver.close()
        driver.switch_to.window(mainPage)
        # driver.minimize_window()
        driver.implicitly_wait(10)
        
    return alertText, caseResultID, errorBody, missingExcel