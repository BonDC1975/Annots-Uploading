import logging
import time
from legsDataInput import legsDataInput
import unicodedata
import re

def normalize(text):
    if text is None or str(text).strip() == "":
        return ""
    
    # Strip leading/trailing spaces, apply Unicode normalization
    text = str(text).strip()
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()


def clean_legislation_name(text):
    text = normalize(text)
    text = re.sub(r'\s*\(.*?\)', '', text)
    return text.strip()

def legsInfo(mNc, legsDict, errorBody, driver, btnChooseCase, mainMnc):
    #Declare main page as main window handle
    driver.minimize_window()
    driver.set_window_position(-4000, -4000)
    mainPage = driver.current_window_handle
    # driver.minimize_window()
    prevLegsData = ""
    prevStateData = ""
    
    if btnChooseCase:
        for item in legsDict:
            try:
                legsData = item[1]
                if not legsData in ["", "none", "None", None]:
                    secData = ""
                    if not item[0] in ["", "none", "None", None]:
                        stateData = str(item[0]).replace("(", "").replace(")", "").strip()
                    else:
                        stateData = clean_legislation_name(item[0])
                    
                    sections = item[2]  # keep raw for splitting
                    sections = normalize(sections)
                    legsData = legsData.replace("  ", "")
                    stateData = stateData.replace("(", "").replace(")", "")
                    stateData = normalize(stateData)
                   
                    if sections != "Sections":
                        if sections in ["", "none", "None", None]:
                            logging.info("processing " + legsData + "...")
                            print(f"\n⏳  processing {legsData} ({stateData})...")
                            # print("\n⏳  processing " + legsData + " " + stateData +"...")
                            prevLegsData, errorBody, prevStateData = legsDataInput(driver, legsData, sections, stateData, errorBody, mNc, mainPage, prevLegsData, prevStateData, mainMnc)
                        else:
                            sections = str(sections)
                            secSplit = sections.split(",")
                            for sections in secSplit:
                                cleaned_section = clean_legislation_name(sections)
                                if cleaned_section not in ["", "none", "None", None]:
                                    logging.info(f"processing {legsData} ({stateData}) section: {sections}...")
                                    print(f"\n⏳  processing {legsData} ({stateData}) section: {sections}...")
                                    prevLegsData, errorBody, prevStateData = legsDataInput(driver, legsData, sections, stateData, errorBody, mNc, mainPage, prevLegsData, prevStateData, mainMnc)
                        time.sleep(5)
            except Exception as e:
                logging.warn(Exception)
                logging.warn('file: legsInfo; error: legislation has an error, skipping to next...')
                print('file: legsInfo; error: legislation has an error, skipping to next...')
                #Concatenate legislation data to error body
                errorBody += str(mNc) + ": " + str(item[0]) + "<br>"
    else:
        print(f"file: legsInfo; {str(mainMnc)} error: case has an error, SUPPRESSED, skipping to next...")
        errorBody += str(mainMnc) + ": Main Case SUPPRESSED <br>"
    
    return errorBody