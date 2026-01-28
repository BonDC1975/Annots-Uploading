from caseDataSplit import caseDataSplit
from selenium.webdriver.common.by import By
import logging
from dupCase import dupCase
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import UnexpectedAlertPresentException
from extract_final_column_E import extract_final_column_E
import time
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def caseData(caseDict, errorBody, driver, mainMnc, missingExcel, excel):
    driver.set_window_position(-4000, -4000)
    limitCounter = 5
    loopCounter = 0
    btnChooseCase = True
    while loopCounter < limitCounter:
        # driver.minimize_window()
        processed_cases = set()

        try:
            if driver.find_element(By.XPATH, '//*[@id="tabAnnotations"]').is_displayed() == True:
                logging.info("clicking annots tab...")
                print("⏳ Clicking Annots Tab...")
                #Click annotations tab
                driver.find_element(By.XPATH, '//*[@id="tabAnnotations"]').click()
                driver.implicitly_wait(10)
                #Declare main page as main window handle
                mainPage = driver.current_window_handle
                #Process every item in cases data info
                
                try:
                    # Wait until btnChooseCase is clickable (visible + enabled) or timeout after 10 sec
                    btnChooseCase = WebDriverWait(driver, 10).until(
                        EC.element_to_be_clickable((By.ID, "btnChooseCase"))
                    )
                    btnChooseCase = True

                except TimeoutException:
                    btnChooseCase = False
                    print("btnChooseCase is not clickable or not present: Main Case SUPPRESSED.")
                    errorBody += f"{str(mainMnc)}: Main Case SUPPRESSED (button not clickable)<br>"

                if btnChooseCase:
                    
                    for item in caseDict:
                        case_cite = item[1]
                        if not case_cite or case_cite in processed_cases:
                            continue

                        try:
                            mNc = item[4]
                            treat = str(item[0]).strip()

                            # Handle alternate cite or date-only fallback
                            if not mNc:
                                if item[5]:
                                    mNc = item[5]
                                elif item[8]:
                                    mNc = "Date only"
                                else:
                                    errorBody += f"{mainMnc}: Missing Case: {case_cite}, Treatment: {treat}<br>"
                                    continue

                            if mNc in [None, "MNC", "", "Date only"]:
                                if mNc == "Date only":
                                    errorBody += f"{mainMnc}: Missing Case: {case_cite}, Treatment: {treat}, Judgment Date: {item[8]}<br>"
                                continue

                            processed_cases.add(case_cite)  # mark as processed

                            if driver.find_element(By.XPATH, '//*[@id="btnChooseCase"]').is_displayed() == True:
                                driver.find_element(By.XPATH, '//*[@id="btnChooseCase"]').click()
                                driver.minimize_window()
                                driver.implicitly_wait(20)

                            logging.info("adding " + mNc + "...")
                            print("\n⏳ adding " + mNc + "...")

                            alertText, caseResultID, errorBody, missingExcel = caseDataSplit(
                                driver, mainPage, mNc, treat, errorBody, mainMnc, missingExcel, excel, case_cite
                            )

                            if "already been entered" in alertText:
                                dupCase(driver, caseResultID, treat)

                        except Exception as e:
                            logging.warning(f"❌ Error in case loop for {case_cite}: {e}")
                            print(f"❌ file: caseData; error processing {case_cite}; skipping to next...")
                            print(e)
                            errorBody += f"{mainMnc}: {case_cite}<br>"
                            continue

                    try:
                        finalColE = extract_final_column_E(caseDict)
                        cleanedFinalColE = [val for val in finalColE if val and str(val).strip()]

                        time.sleep(3)
                        cells = driver.find_elements(By.XPATH, '//*[@id="annotTableTbl"]/tbody/tr/td[5]')

                        column_values = [cell.text for cell in cells]

                        matched_items = []
                        unmatched_items = []

                        for col_val in column_values:
                            if any(fce in col_val for fce in cleanedFinalColE):
                                matched_items.append(col_val)
                            else:
                                unmatched_items.append(col_val)

                        if not unmatched_items:
                            print("\n✅ All Parallel Cases are present in Annots File.")
                            print("\nCases in Annots File:")
                            for item in matched_items:
                                print("-", item)
                        else:
                            print("\n❌ Not all Parallel Cases are present in Annots File..")
                            print("\nNot included in Annots File:")
                            for item in unmatched_items:
                                print("-", item)

                            cell_count = 0
                            for item in unmatched_items:
                                for cell in cells:
                                    try:
                                        if item in cell.text:
                                            print(f"\n🔄 Clicking the cell with text: {item}")
                                            cell.click()

                                            print("⏳ Locating delete button...")
                                            delButton = driver.find_elements(By.ID, 'btnDeleteAnnotCase')
                                            try:
                                                if delButton:
                                                    print("🧨 Clicking delete button and popup alert...")
                                                    delButton[0].click()

                                                    WebDriverWait(driver, 5).until(EC.alert_is_present())
                                                    alert = Alert(driver)
                                                    print(f"\n⚠️ Alert Text: {alert.text}")
                                                    alert.accept()
                                                    print("✅ Ok")

                                                    try:
                                                        WebDriverWait(driver, 3).until(EC.alert_is_present())
                                                        alert2 = Alert(driver)
                                                        alert2.accept()
                                                        print("✅ Deleted Successfully.")
                                                    except TimeoutException:
                                                        print("ℹ️ No second alert appeared.")
                                            except UnexpectedAlertPresentException:
                                                try:
                                                    alert = Alert(driver)
                                                    print(f"⚠️ Unexpected Alert Caught: {alert.text}")
                                                    alert.accept()
                                                    print("✅ Unexpected alert accepted")
                                                except Exception as inner_e:
                                                    print(f"❌ Failed to handle unexpected alert: {type(inner_e).__name__} - {inner_e}")

                                            time.sleep(1)
                                            cells = driver.find_elements(By.XPATH, '//*[@id="annotTableTbl"]/tbody/tr/td[5]')
                                            break
                                    except Exception as e:
                                        print(f"❌ Click Error at cell {cell_count}: {e}")
                                    finally:
                                        cell_count += 1

                    except Exception as e:
                        print(f"❌ Error in extracting parallel cases: {e}")

                else:
                    btnChooseCase = False
                    print(f"file: caseData; {str(mainMnc)} error: case has an error, SUPPRESSED, skipping to next...")
                    errorBody += str(mainMnc) + ": Main Case SUPPRESSED <br>"
                break
            else:
                loopCounter +=1
        except (NoSuchElementException, Exception) as errors:
            logging.warning(errors)
            logging.warning('file: caseData; error: case has an error, skipping to next...')
            print(f"file: caseData; {str(mNc)} error: case has an error, skipping to next...")
            errorBody += str(mainMnc) + ": Missing Case: "+ case_cite + ": " + str(mNc) + ", Treatment: " + str(treat) + "<br>"
        
    return errorBody, missingExcel, btnChooseCase, mainMnc