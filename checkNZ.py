from lawNow import lawNow
import logging
from statAdd import statAdd
import unicodedata
import re

def normalize(text):
    if text is None or str(text).strip() == "":
        return ""
    
    text = str(text).strip().lower()  # convert to lowercase here
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()

def checkNZ(driver, legsData, stateData, errorBody, mNc, casePage):
    driver.set_window_position(-4000, -4000)
    # driver.minimize_window()
    caseAffectedRow = ""
    Leg_ID = ""
    legsData_Norm = normalize(legsData)
    stateData_norm = normalize(stateData)
    try:
        if stateData_norm in ['cth', 'nsw', 'act', 'nt', 'qld','sa', 'tas', 'vic', 'wa', 'nz']:
            if stateData not in ("nz", "NZ", "", None, 'None', 'Non', 'non') and "convention" not in legsData_Norm:
                print('legislation is not found, checking lawnow...')
                logging.info('legislation is not found, checking lawnow...')
                errorBody, statFound, Leg_ID = lawNow(legsData, stateData, errorBody, mNc, casePage, driver)
                if statFound == True: # and (not stateData in ["", "None", "Non", None]):
                    #Add the legislations manually via maintenance button
                    print('checkNZ If: 🔄  adding the legislation via statute maintenance...')
                    logging.info('adding the legislation via statute maintenance...')
                    errorBody, caseAffectedRow = statAdd(driver, legsData, stateData, Leg_ID, errorBody, mNc)
                else:
                    print('checkNZ Else: 🔄  adding the legislation via statute maintenance...')
                    logging.info('adding the legislation via statute maintenance...')
                    errorBody, caseAffectedRow = statAdd(driver, legsData, stateData, Leg_ID, errorBody, mNc)
            else:
                #Add the legislations manually via maintenance button
                print('checkNZ Else(outer loop): 🔄  adding the legislation via statute maintenance...')
                logging.info('adding the legislation via statute maintenance...')
                errorBody, caseAffectedRow = statAdd(driver, legsData, stateData, Leg_ID, errorBody, mNc)
    except Exception as e:
        errorBody += "CheckNZ: " + str(mNc) + ": " + str(legsData) + "<br>"
    
    return errorBody, caseAffectedRow