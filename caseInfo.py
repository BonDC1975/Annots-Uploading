from citationSearch import citationSearch
from annotsSplit import annotsSplit
from selenium.webdriver.common.by import By
import logging
from selenium.common.exceptions import NoSuchElementException
import time

def caseInfo(caseInfoDict, errorBody, driver):
    mNcData = caseInfoDict[1]
    #If folder to process is journals, take note of volume
    mNcYear, mNcVolume, mNcReport, mNcPage = annotsSplit(mNcData[2])
    mNc = mNcData[2]
    logging.info("processing " + mNc + "...")
    print("⏳  processing " + mNc + "...")
    limitCounter = 5
    loopCounter = 0
    mainCaseFound = False

    while loopCounter < limitCounter:
        try:
            if driver.find_element(By.XPATH, '/html/body/form/table[3]').is_displayed() == True:
                #Search case data info
                citationSearch(mNcYear, mNcVolume, mNcReport, mNcPage, driver)
                driver.implicitly_wait(10)
                #time.sleep(3)
                driver.minimize_window()
                while loopCounter < limitCounter:
                    #If result table is loaded, proceed
                    if driver.find_element(By.XPATH, '//*[@id="tblSearchResult"]').is_displayed() == True:
                        #Get case ID and concatenate it to the casebase tool site
                        caseID = driver.find_element(By.XPATH, '//*[@id="tblSearchResult"]/tbody/tr/td[1]').text
                        driver.get("http://10.181.162.87/Casebaseau/Home/casedetail?caseid=" + caseID)
                        # driver.implicitly_wait(10)
                        time.sleep(3)
                        mainCaseFound = True
                        break
                    else:
                        loopCounter +=1
                break
            else:
                loopCounter +=1
        except (NoSuchElementException, Exception) as errors:
            logging.warning(errors)
            logging.warning('file: caseInfo; error: case has no webtool entry, skipping to next...')
            print('file: caseInfo; error: case has no webtool entry, skipping to next...')
            errorBody += str(mNc) + " has no webtool entry, all items in this main case is not uploaded<br>"
            break
               
    return errorBody, mNc, mainCaseFound