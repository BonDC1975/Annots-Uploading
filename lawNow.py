from selenium.webdriver.common.by import By
from session import session
import logging
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException


def lawNow(legsData, stateData, errorBody, mNc, casePage, driver):
    driver.set_window_position(-4000, -4000)
    statFound = False
    dropdown_items_Found = False
    loopcounter = 0
    counter = 10
    Leg_ID = ""
    MAX_RETRIES = 5
    lawNowDriver = session()
    lawNowDriver.get("https://cms.cert.caas-au.aicat-prod.me/microapp/cms/content-center")  # //*[@id="au_legislation_cms_app"]  //*[@id="pane-Bill"]//button[contains(text(), "Search")]
    #lawNowDriver.minimize_window()
    lawNowDriver.maximize_window()
    driver.set_window_position(-4000, -4000)
    lawNowDriver.implicitly_wait(30)
    try:
        if lawNowDriver.find_element(By.XPATH, '//*[@id="au_legislation_cms_app"]/div/div[2]/div/button').is_displayed() == True:

            for i in range(MAX_RETRIES):
                try:
                    lawNowDriver.find_element(By.XPATH, '//*[@id="au_legislation_cms_app"]/div/div[2]/div/button').click()  #  DrpDwndiv
                    lawNowDriver.implicitly_wait(30)
                    break
                except StaleElementReferenceException:
                    if i == MAX_RETRIES - 1:
                        raise
                    print(f"Stale element caught. Retrying click attempt (au_legislation_cms_app) {i+1}/{MAX_RETRIES}...")
            
            for i in range(MAX_RETRIES):
                try:
                    input_el = lawNowDriver.find_element(By.XPATH, "//input[@placeholder='Select']")
                    input_el.send_keys(Keys.ARROW_DOWN)
                    lawNowDriver.implicitly_wait(20)
                    break
                except StaleElementReferenceException:
                    if i == MAX_RETRIES - 1:
                        raise
                    print(f"Stale element caught. Retrying click attempt (input_el) {i+1}/{MAX_RETRIES}...")

            while loopcounter < counter:
                dropdown_items = lawNowDriver.find_elements(By.XPATH, "//ul[contains(@class, 'el-select-dropdown__list')]/li")

                if dropdown_items:
                    dropdown_items_Found = True
                    time.sleep(2)
                    break  # Exit loop when items are found
                time.sleep(1)  # Wait a bit before trying again
                loopcounter += 1
                
            if dropdown_items_Found == True:
                try:
                
                    for item in dropdown_items:
                        if stateData in item.text.strip():
                            print(f"✅  Found and 🔄  clicked: {item.text.strip()}")
                            item.click()
                            break

                    if "Rule" in legsData or "Regulation" in legsData:
                        lawNowDriver.find_elements(By.ID, 'tab-Subleg')[0].click()  
                        print("processing subleg...")
                        lawNowDriver.implicitly_wait(10)
                        lawNowDriver.find_element(By.XPATH, '/html/body/div[1]/div/div[2]/div[2]/div/div[2]/div[3]/form/div[1]/div[2]/div/div/div/input').send_keys(legsData, Keys.ENTER)
                        time.sleep(3)
                        
                        try:
                            WebDriverWait(lawNowDriver, 10).until(EC.presence_of_element_located((By.XPATH, "//*[@id='pane-Subleg']//table")))

                            WebDriverWait(lawNowDriver, 10).until(EC.presence_of_element_located((By.XPATH, "//*[@id='pane-Subleg']//table/tbody/tr[1]")))
                            
                            rows = lawNowDriver.find_elements(By.XPATH, "//*[@id='pane-Subleg']//table/tbody/tr")
                            
                            for index, row in enumerate(rows):
                                try:
                                    Leg_ID = row.find_element(By.XPATH, '//*[@id="pane-Subleg"]//tr/td[1]').text.strip()
                                    Leg_Title = row.find_element(By.XPATH, '//*[@id="pane-Subleg"]//tr/td[2]').text.strip()
                                    

                                    if legsData.lower() in Leg_Title.lower():
                                        statFound = True
                                        print(f"Row {index + 1}:\n  Leg ID: {Leg_ID}\n  Leg Title: {Leg_Title}")
                                        Leg_ID = stateData + "_REG_" + Leg_ID
                                        print(f'Updated Leg ID to {Leg_ID}...')
                                        print(f'✅  Match found: "{legsData}" exists in LawNow.')
                                        lawNowDriver.close()
                                        return errorBody, statFound, Leg_ID  # Success

                                except Exception as row_err:
                                    print(f"⚠️  Skipping malformed row {index + 1}: {row_err}")

                            print(f"❌  No match found for: {legsData}")
                            lawNowDriver.close()
                            return False

                        except TimeoutException:
                            lawNowDriver.close()
                            #driver.switch_to.window(casePage)
                            print(f"❌  Timeout: Rows not found for: {legsData}")
                            return errorBody, statFound, Leg_ID

                    elif "Act" in legsData:
                        lawNowDriver.find_elements(By.ID, 'tab-Act')[0].click()
                        print("processing act...")
                        lawNowDriver.implicitly_wait(10)
                        lawNowDriver.find_element(By.XPATH, '/html/body/div[1]/div/div[2]/div[2]/div/div[2]/div[2]/form/div[1]/div[2]/div/div/div/input').send_keys(legsData, Keys.ENTER)
                        time.sleep(3)
                        
                        try:
                            WebDriverWait(lawNowDriver, 10).until(EC.presence_of_element_located((By.XPATH, "//*[@id='pane-Act']//table")))

                            WebDriverWait(lawNowDriver, 10).until(EC.presence_of_element_located((By.XPATH, "//*[@id='pane-Act']//table/tbody/tr[1]")))
                            
                            rows = lawNowDriver.find_elements(By.XPATH, "//*[@id='pane-Act']//table/tbody/tr")
                            
                            for index, row in enumerate(rows):
                                try:
                                    Leg_ID = row.find_element(By.XPATH, "./td[1]/div/div").text.strip()
                                    Leg_Title = row.find_element(By.XPATH, "./td[2]/div/div").text.strip()

                                    if legsData.lower() in Leg_Title.lower():
                                        statFound = True
                                        print(f"Row {index + 1}:\n  Leg ID: {Leg_ID}\n  Leg Title: {Leg_Title}")
                                        Leg_ID = stateData + "_ACT_" + Leg_ID
                                        print(f'Updated Leg ID to {Leg_ID}...')
                                        print(f'✅  Match found: "{legsData}" exists in LawNow.')
                                        lawNowDriver.close()
                                        return errorBody, statFound, Leg_ID  # Success

                                except Exception as row_err:
                                    print(f"⚠️  Skipping malformed row {index + 1}: {row_err}")

                            print(f"❌  No match found for: {legsData}")
                            lawNowDriver.close()
                            #driver.switch_to.window(casePage)
                            errorBody += str(mNc) + ": " + str(legsData) + " - not found.<br>"
                            return errorBody, statFound, Leg_ID

                        except TimeoutException:
                            lawNowDriver.close()
                            #driver.switch_to.window(casePage)
                            errorBody += str(mNc) + ": " + str(legsData) + " - not found.<br>"
                            print(f"❌  Timeout: Rows not found for: {legsData}")
                            return errorBody, statFound, Leg_ID
                except Exception as e:
                    lawNowDriver.close()
                    #driver.switch_to.window(casePage)
                    print(f'❌  LawNow page not loaded properly.') 
                    errorBody += str(mNc) + ": " + str(legsData) + " - not found.<br>"  
                    return errorBody, statFound, Leg_ID 
            else:
                print(f'dropdown_items_Found: False')

    except Exception as e:
        logging.warn(e)
        logging.warn('file: lawnow; error: legislation has an error, {str(mNc)}: {str(legsData)} not found, skipping to next...')
        print(f'file: LawNow; error: legislation has an error, {str(mNc)}: {str(legsData)} not found, skipping to next...')
        #Concatenate legislation data to error body
        errorBody += str(mNc) + ": " + str(legsData) + " - not found.<br>"
        lawNowDriver.close()

    return errorBody, statFound, Leg_ID

