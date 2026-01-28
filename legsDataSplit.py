from selenium.webdriver.common.by import By
from handlerPage import handlerPage
from selenium.webdriver.common.alert import Alert
from statDupCase import statDupCase
from selenium.common.exceptions import NoSuchElementException
import logging
import time

def legsDataSplit(driver, mainPage, legsData, sections, stateData, errorBody, mNc):
    driver.set_window_position(-4000, -4000)
    #Select sub handles for browser switching
    casePage = handlerPage(driver, mainPage)
    
    limitCounter = 2
    loopCounter = 0
    caseAffectedFound = False
    #Switch to browser that popped out
    # driver.set_window_position(-4000, -4000)
    driver.switch_to.window(casePage)
    driver.minimize_window()
    

    try:
        if driver.find_element(By.XPATH, '//*[@id="txtFindStatute"]').is_displayed() == True:
            #Search for the legislation data
            driver.find_element(By.XPATH, '//*[@id="txtFindStatute"]').send_keys(legsData)
            #driver.implicitly_wait(20)
            time.sleep(1)
            driver.find_element(By.XPATH, '//*[@id="btnSearch"]').click()
            # driver.implicitly_wait(20)
            time.sleep(4)
            # while loopCounter < limitCounter:
            try:
                if driver.find_element(By.XPATH, '//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table').is_displayed() == True:
                    #Select the result and click the OK button to return to the main page
                    errorBody, caseAffectedFound = statDupCase(driver, legsData, stateData, errorBody, mNc, casePage, mainPage, caseAffectedFound)
                    # break
                # else:
                #     loopCounter +=1
            except Exception as e:
                print(f'legsDataSplit: Error: statDupCase loop exception\n{str(e)}')
                errorBody += str(mNc) + ": " + str(legsData) + " section:" + str(sections) + "<br>"    
        #Switch to main page and continue flow
        # driver.set_window_position(-4000, -4000)
        driver.switch_to.window(mainPage)
        # driver.minimize_window()
        driver.implicitly_wait(10)
        if caseAffectedFound == True:
            value = driver.find_element(By.XPATH, '//*[@id="txtStatute"]').get_attribute("value")
            # if value.strip() != "":
            if not sections in ["", "none", "None", None]:
                #Input treatment and click add button to finish
                driver.find_element(By.XPATH, '//*[@id="txtStatuteSect"]').send_keys(sections)
                driver.implicitly_wait(10)
            driver.find_element(By.XPATH, '//*[@id="btnAddStatute"]').click()
            #Get alert text for output variable
            alertPop = Alert(driver)
            if alertPop.text == "Unable to add Statutes.":
                print('⚠️  ' + alertPop.text + ' Already added.')
            else:
                if not sections in ["", "none", "None", None]:
                    print(f'✅  {str(legsData)} {str(stateData)} section: {str(sections)} added.')
                else:
                    if value.strip() != "":
                        print(f'✅  {str(legsData)} {str(stateData)} added.')
                    else:
                        print(f'✅  {str(legsData)} {str(stateData)} not valid.')
            alertPop.accept()
        else:
            errorBody += str(mNc) + ": " + str(legsData) + " section:" + str(sections) + "<br>"
    except Exception as e:
        logging.warn(e)
        logging.warn('file: legsDataSplit; error: legislations has an error, skipping to next...')
        print('file: legsDataSplit; error: legislations has an error, skipping to next...')
        #If any input data errors, store in errorbody for logs
        errorBody += str(mNc) + ": " + str(legsData) + " section:" + str(sections) + "<br>"
        #Close sub-window and switch back to main page
        driver.close()
        # driver.set_window_position(-4000, -4000)
        driver.switch_to.window(mainPage)
        # driver.minimize_window()
        driver.implicitly_wait(10)
    
    return errorBody