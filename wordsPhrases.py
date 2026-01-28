import logging
from selenium.webdriver.common.by import By
from wPDataSplit import wPDataSplit
from wPtableDupCase import wPtableDupCase
import unicodedata
import re

def normalize(text):
    if text is None or str(text).strip() == "":
        return ""
    
    # Strip leading/trailing spaces, apply Unicode normalization
    text = str(text).strip()
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()

def wordsPhrases(mNc, wPDict, errorBody, driver, btnChooseCase, mainMnc):
    #Declare main page as main window handle
    driver.set_window_position(-4000, -4000)
    mainPage = driver.current_window_handle
    
    
    # driver.maximize_window()
    driver.minimize_window()
    driver.execute_script("window.scrollTo(0, 500);")
    if btnChooseCase:
        for item in wPDict:
            if not item[0] in ["", None, "Words&Phrases", "Words and Phrases", "Words & Phrases"]:
                wPData = normalize(item[0])
                context = normalize(item[1])
                logging.info("processing " + wPData + "...")
                print("\nWords & Phrases: processing " + wPData + "...")
                limitCounter = 5
                loopCounter = 0
                contextCount = 1
                while loopCounter < limitCounter:
                    try:
                        #Check if context is two or more to be deleted in next iteration
                        # if ";" in context:
                        #     contextSplit = context.split(";")
                        #     contextCount = len(contextSplit)
                        # #Process each words & phrases
                        # for count in range(contextCount):
                        #     if contextCount == 1:
                        #         contextFinal = context
                        #     elif contextCount > 1:
                        #         contextFinal = contextSplit[count]
                            #Check if word is already present
                        contextFinal = context
                        dupData = wPtableDupCase(driver, wPData, contextFinal)

                        if dupData == "duplicate":
                            logging.info('words and phrases already added, skipping to next...')
                            print(f'⚠️  Words and Phrases {str(wPData)} already added, skipping to next...')
                        else:
                            
                        # Always re-locate the element to avoid stale reference
                            btn_choose_words = driver.find_element(By.XPATH, '//*[@id="btnChooseWords"]')

                            if btn_choose_words.is_displayed():
                                driver.execute_script("arguments[0].click();", btn_choose_words)
                                # driver.minimize_window()
                                driver.implicitly_wait(10)

                            # Process each info
                            errorBody = wPDataSplit(driver, mainPage, wPData, contextFinal, errorBody, mNc)
                            
                        break
                    except Exception as e:
                        logging.warn(Exception)
                        logging.warn('file: wordsPhrases; error: words & phrases has an error, skipping to next...')
                        print('⚠️ file: wordsPhrases; error: words & phrases has an error, skipping to next...')
                        print(e)
                        #Concatenate words & phrases data to error body
                        errorBody += str(mNc) + ": " + str(wPData) + "<br>"
                        break
    else:
        print(f"file: wordsPhrases; {str(mainMnc)} error: case has an error, SUPPRESSED, skipping to next...")
        errorBody += str(mainMnc) + ": Main Case SUPPRESSED <br>"

    return errorBody