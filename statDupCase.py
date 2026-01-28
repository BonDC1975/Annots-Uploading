from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from statLoop import statLoop
from checkNZ import checkNZ
import time
import unicodedata
import re

# def normalize(text):
#     if not isinstance(text, str):
#         text = str(text)
#     text = unicodedata.normalize("NFKD", text)
#     text = text.encode("ascii", "ignore").decode()
#     text = text.replace('\xa0', ' ')
#     text = re.sub(r'\s+', ' ', text)
#     return text.lower().strip()
def normalize(text):
    if text is None or str(text).strip() == "":
        return ""
    
    text = str(text).strip().lower()  # convert to lowercase here
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()

def clean_legislation_name(text):
    text = normalize(text)
    text = re.sub(r'\s*\(.*?\)', '', text)  # Remove anything in parentheses
    return text.strip()


def statDupCase(driver, legsData, stateData , errorBody, mNc, casePage, mainPage, caseAffectedFound):
    driver.set_window_position(-4000, -4000)
    caseAffectedRow = ""
    loopcounter = 0
    counter = 7
    
    stateData_norm = normalize(stateData)
    legsData_norm = clean_legislation_name(legsData)
    #If table result is shown, proceed
    time.sleep(2)
    tableID = driver.find_element(By.XPATH, '//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table')
    #Get length of rows for the statutes table for range
    tableRowLen = len(tableID.find_elements(By.TAG_NAME, "tr"))
    try:
        # print(f'tableRowLen = {str(tableRowLen)}')
        if tableRowLen == 1:
            if stateData_norm not in ['Singapore', 'US', 'India', 'Malaysia', 'Canada']:
                errorBody, caseAffectedRow = checkNZ(driver, legsData, stateData, errorBody, mNc, casePage)
        elif tableRowLen > 1:
            time.sleep(3)
            if tableRowLen > 2:
                caseAffectedRow, caseAffectedFound, errorBody = statLoop(driver, legsData, stateData, tableRowLen, tableID, errorBody, mNc)

                if caseAffectedRow in ["", None]: # if not caseAffectedRow in ["", None]:
                    errorBody, caseAffectedRow = checkNZ(driver, legsData, stateData, errorBody, mNc, casePage)
                    caseAffectedRow, caseAffectedFound, errorBody = statLoop(driver, legsData, stateData, tableRowLen, tableID, errorBody, mNc)
                    
            elif tableRowLen == 2:
                tableState = tableID.find_element(By.XPATH, '//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table/tbody/tr[2]/td[4]').text
                # //*[@id="Statutes"]/table/tbody/tr/td/div[2]/table/tbody/tr[2]/td[3]
                tableLegs = tableID.find_element(By.XPATH, '//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table/tbody/tr[2]/td[3]').text
                tableLegID = tableID.find_element(By.XPATH, '//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table/tbody/tr[2]/td[2]').text
                tableLegs_norm = clean_legislation_name(str(tableLegs))
                tableState_norm = normalize(str(tableState))
                tableLegID_norm = normalize(str(tableLegID))
                #Check state first if the same with case
                if tableState_norm == stateData_norm and legsData_norm == tableLegs_norm or stateData_norm in tableLegID_norm:
                    # caseAffectedRow, caseAffectedFound, errorBody = statLoop(driver, legsData, stateData, tableRowLen, tableID, errorBody, mNc) 
                    caseAffectedRow = 2
                    caseAffectedFound = True             
                # elif stateData in ["", None, 'None', 'none']:
                # #     caseAffectedRow, caseAffectedFound, errorBody = statLoop(driver, legsData, stateData, tableRowLen, tableID, errorBody, mNc)
                else:
                    if stateData_norm in ['cth', 'nsw', 'act', 'malaysia', 'qld','sa', 'tas', 'vic', 'wa', 'nz']:
                        errorBody, caseAffectedRow = checkNZ(driver, legsData, stateData, errorBody, mNc, casePage)
    except Exception as e:
        print(f'statDupCase: IF/ELSE block\n{str(e)}')
        errorBody += "statDupCase: " + str(mNc) + ": " + str(legsData) + "<br>"
    
    try:
        driver.switch_to.window(casePage)
        
        tableID = None
        retry_count = 0
        max_retries = 5

        while retry_count < max_retries:
            try:
                time.sleep(2)
                tableID = driver.find_element(By.XPATH, '//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table')
                break
            except Exception as e:
                retry_count += 1
                print(f'Retrying to find table... ({retry_count}/{max_retries})')
        
        if tableID is None:
            raise Exception("tableID not found after retries.")

    except Exception as e:
        print(f'statDupCase error during table detection or switch: {str(e)}')
        errorBody += "statDupCase: " + str(mNc) + ": " + str(legsData) + "<br>" 

    else:
        try:
            if tableID.is_displayed():
                # print('tableID is displayed.')

                if caseAffectedRow != "":
                    try:
                        driver.refresh()
                        loopcounter = 0  # Make sure loopcounter is initialized
                        while loopcounter < counter:
                            tabResult = driver.find_elements(By.XPATH,f'//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table/tbody/tr[{caseAffectedRow}]/td[5]')
                            if tabResult:
                                time.sleep(2)
                                tabResult[0].click()
                                time.sleep(1)
                                driver.find_element(By.XPATH, '//*[@id="btnOK"]').click()
                                caseAffectedFound = True
                                # print('tabResult clicked.')
                                break
                            time.sleep(1)
                            loopcounter += 1
                        # After attempting row click, return to main page
                        driver.switch_to.window(mainPage)
                        # driver.minimize_window()
                        driver.implicitly_wait(10)

                    except Exception as e_inner:
                        print(f'statDupCase: Error selecting table row: {str(e_inner)}')
                        errorBody += f"{mNc}: {legsData} - Not Found.<br>"
                else:
                    print('caseAffectedRow is empty. Closing.')
                    caseAffectedFound = False
                    errorBody = errorBody
                    driver.find_element(By.XPATH, '//*[@id="btnClose"]').click()
                    driver.switch_to.window(mainPage)
                    # driver.minimize_window()
                    driver.implicitly_wait(10)
            else:
                print('tableID is not displayed.')

        except Exception as e_outer:
            print(f'statDupCase tableID Block error: {str(e_outer)}')
            errorBody += "statDupCase: " + str(mNc) + ": " + str(legsData) + "<br>"
            driver.close()
            driver.switch_to.window(mainPage)
            # driver.minimize_window()
            driver.implicitly_wait(10)
    # print(f'caseAffectedFound: {str(caseAffectedFound)}')        
    return errorBody, caseAffectedFound