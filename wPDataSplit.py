from selenium.webdriver.common.by import By
from handlerPage import handlerPage
from selenium.webdriver.common.alert import Alert
from wPdupCase import wPdupCase
from selenium.common.exceptions import NoSuchElementException, UnexpectedAlertPresentException, TimeoutException, NoAlertPresentException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging
import time

def wPDataSplit(driver, mainPage, wPData, context, errorBody, mNc):
    #Select sub handles for browser switching
    driver.set_window_position(-4000, -4000)
    casePage = handlerPage(driver, mainPage)
    limitCounter = 5
    loopCounter = 0
    #Switch to browser that popped out
    driver.switch_to.window(casePage)
    driver.minimize_window()
    try:
        time.sleep(3)
        if driver.find_element(By.XPATH, '//*[@id="txtFindWords"]').is_displayed() == True:
            #Search for the words & phrases data
            driver.find_element(By.XPATH, '//*[@id="txtFindWords"]').send_keys(wPData)
            time.sleep(2)
            driver.find_element(By.NAME, 'btnSearch').click()
            time.sleep(3)
            while loopCounter < limitCounter:
                if driver.find_element(By.XPATH, '//*[@id="WordPhrase"]/table/tbody/tr/td/div[2]/table').is_displayed() == True:
                    #Select the result and click the OK button to return to the main page
                    wPdupCase(driver, wPData)
                    break
                else:
                    loopCounter +=1
        #Switch to main page and continue flow
        driver.switch_to.window(mainPage)
        driver.minimize_window()
        driver.implicitly_wait(10)
        #Input treatment and click add button to finish
        
        driver.find_element(By.XPATH, '//*[@id="txtDefinition"]').send_keys(context)
        driver.find_element(By.XPATH, '//*[@id="btnAddWords"]').click()
        time.sleep(2)
        try:
                WebDriverWait(driver, 5).until(EC.alert_is_present())
                alert = driver.switch_to.alert
                print(f"✅ Alert Text: {alert.text}")
                alert.accept()
                print(f'✅ Words and Phrases "{str(wPData)}" added.')
        except TimeoutException:
            print("❌ Alert did not appear after clicking the button.")
        except NoAlertPresentException:
            print("❌ Tried to switch to alert, but it was already gone.")

        except UnexpectedAlertPresentException:
            print("⚠️ Unexpected alert popped before click completed. Trying to handle it...")
            try:
                alert = driver.switch_to.alert
                print(f"✅ Alert Text: {alert.text}")
                alert.accept()
                print(f'✅ Words and Phrases "{str(wPData)}" added.')
            except NoAlertPresentException:
                print("❌ Alert was gone before we could switch to it.")

        
    except Exception as e:
        logging.warning(Exception)
        logging.warning('file: wPDataSplit; error: words & phrases has an error, skipping to next...')
        print(f'file: wPDataSplit; error: words & phrases has an error, skipping to next...\n{str(e)}')
        #If any input data errors, store in errorbody for logs
        errorBody += str(mNc) + ": " + str(wPData) + "<br>"
        #Close sub-window and switch back to main page
        driver.close()
        driver.switch_to.window(mainPage)
        driver.minimize_window()
        driver.implicitly_wait(10)
        
    return errorBody