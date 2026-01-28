from selenium.webdriver.common.by import By
from legsDataSplit import legsDataSplit
from selenium.webdriver.common.alert import Alert
import time

def legsDataInput(driver, legsData, sections, stateData, errorBody, mNc, mainPage, prevLegsData, prevStateData, mainMnc):
    driver.minimize_window()
    driver.set_window_position(-4000, -4000)
    limitCounter = 2
    loopCounter = 0
    try:
        while loopCounter < limitCounter:
            #Process each section
            try:
                if driver.find_element(By.XPATH, '//*[@id="btnChooseStatute"]').is_displayed() == True:
                    if driver.find_element(By.XPATH, '//*[@id="btnChooseCase"]').is_enabled():  # //*[@id="txtStatute"]
                       
                            if prevLegsData == legsData and prevStateData == stateData:
                                if not sections in ["", "none", "None", None]:
                                    time.sleep(2)
                                    driver.find_element(By.XPATH, '//*[@id="txtStatuteSect"]').clear()
                                    driver.find_element(By.XPATH, '//*[@id="txtStatuteSect"]').send_keys(sections)
                                    time.sleep(2)
                                    driver.find_element(By.XPATH, '//*[@id="btnAddStatute"]').click()
                                    time.sleep(3)
                                    #Get alert text for output variable
                                    alertPop = Alert(driver)
                                    if alertPop.text == "Unable to add Statutes.":
                                        print("⚠️  " + alertPop.text + ' Already added.')
                                    else:
                                        print("✅  " + str(legsData) + " (" + str(stateData)+ ") " + str(sections) +" added.")
                                    alertPop.accept()
                            else:
                                #Start by clicking the 3 dots (...) beside add button
                                driver.find_element(By.XPATH, '//*[@id="btnChooseStatute"]').click()
                                # driver.minimize_window()
                                driver.implicitly_wait(20)
                                #Process each legislation info
                                errorBody = legsDataSplit(driver, mainPage, legsData, sections, stateData, errorBody, mNc)
                            # if prevLegsData != legsData and prevStateData != stateData:
                            prevLegsData = legsData
                            prevStateData = stateData
                            # print(f'{prevLegsData} = {legsData}\n {prevStateData} = {stateData}')
                    break
            except Exception as e:
                errorBody += str(mainMnc) + ": " + str(mNc) + ": " + str(legsData) + " section:" + str(sections) + "<br>"
                print(f'legsDataInput error: {errorBody}\n{e}')
                
                
        else:
            loopCounter += 1
    except Exception as e:
        errorBody += "LegsDataInput: " + str(mNc) + ": " + str(legsData) + "<br>"
        driver.close()
        driver.switch_to.window(mainPage)
        # driver.minimize_window()
        driver.implicitly_wait(10)

    return prevLegsData, errorBody, prevStateData