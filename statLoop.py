# from selenium.webdriver.common.by import By
# from checkNZ import checkNZ
# import unicodedata
# import re


# def normalize(text):
#     if not isinstance(text, str):
#         text = str(text)
#     text = unicodedata.normalize("NFKD", text)
#     text = text.encode("ascii", "ignore").decode()
#     text = text.replace('\xa0', ' ')
#     text = re.sub(r'\s+', ' ', text)
#     return text.lower().strip()

# def clean_legislation_name(text):
#     text = normalize(text)
#     text = re.sub(r'\s*\(.*?\)', '', text)  # Remove anything in parentheses
#     return text.strip()


# def statLoop(driver, legsData, stateData, tableRowLen, tableID):
#     driver.minimize_window()
#     caseAffectedCount = 0
#     caseAffectedRow = ""
#     caseAffectedID = ""
#     caseAffectedFound = False  

#     for row in range(2, tableRowLen + 1):
#         tableLegsData = tableID.find_element(By.XPATH, f'//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table/tbody/tr[{row}]/td[3]').text

#         if clean_legislation_name(legsData) == clean_legislation_name(tableLegsData):
#             print(f'legsData = {clean_legislation_name(legsData)} == tableLegsData = {clean_legislation_name(tableLegsData)}')
#             tableRowAffected = tableID.find_element(By.XPATH, f'//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table/tbody/tr[{row}]/td[5]').text
#             tableState = tableID.find_element(By.XPATH, f'//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table/tbody/tr[{row}]/td[4]').text
            
#             normalized_state = clean_legislation_name(stateData)
#             normalized_table_state = clean_legislation_name(tableState)

#             if normalized_state in ("", "none", "None", None):
#                 rowMatchFound = True
#             elif normalized_state == normalized_table_state:
#                 rowMatchFound = True
#             else:
#                 rowMatchFound = False
#             if rowMatchFound:
#                 caseAffectedFound = True  # Set this if *any* matching row was found
#                 caseAffected = int(tableRowAffected) if tableRowAffected.strip().isdigit() else 0
#                 tableLegsID = tableID.find_element(By.XPATH, f'//*[@id="Statutes"]/table/tbody/tr/td/div[2]/table/tbody/tr[{row}]/td[2]').text
#                 print(f'caseAffected = {str(caseAffected)}')

#                 if caseAffectedID in ["", None]:
                
#                     if tableLegsID in ["", None]:
#                         if caseAffected > caseAffectedCount or caseAffectedRow in ["", None]:
#                             caseAffectedCount = caseAffected
#                             caseAffectedRow = row
#                     else:
#                         caseAffectedID = tableLegsID
#                         caseAffectedCount = caseAffected
#                         caseAffectedRow = row
#                 else:
#                     if tableLegsID not in ["", None]:
#                         if caseAffected > caseAffectedCount:
#                             caseAffectedCount = caseAffected
#                             caseAffectedRow = row
#                 return caseAffectedRow, caseAffectedFound
#             #break  
#     print(f'caseAffectedRow = {caseAffectedRow}, caseAffectedFound = {caseAffectedFound}')
#     return caseAffectedRow, caseAffectedFound
from selenium.webdriver.common.by import By
import unicodedata
import re

def normalize(text):
    if text is None or str(text).strip() == "":
        return ""
    text = str(text).strip().lower()
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()

def clean_legislation_name(text):
    if text is None:
        return ""
    text = normalize(text)
    text = re.sub(r'\s*\(.*?\)', '', text)  # Remove anything in parentheses
    return text.strip()

def statLoop(driver, legsData, stateData, tableRowLen, tableID, errorBody, mNc):
    # driver.minimize_window()
    caseAffectedRow = ""
    caseAffectedCount = -1
    caseAffectedFound = False

    normalized_Legs = clean_legislation_name(legsData)
    normalized_state = normalize(stateData)

    try:
        rows = []
        for row in range(2, tableRowLen + 1):
            try:
                legsID = tableID.find_element(By.XPATH, f'.//tr[{row}]/td[2]').text.strip()
                legsDataText = tableID.find_element(By.XPATH, f'.//tr[{row}]/td[3]').text.strip()
                stateText = tableID.find_element(By.XPATH, f'.//tr[{row}]/td[4]').text.strip()
                affectedText = tableID.find_element(By.XPATH, f'.//tr[{row}]/td[5]').text.strip()

                rows.append({
                    "row_index": row,
                    "legs_id": normalize(legsID),
                    "legs_data": clean_legislation_name(legsDataText),
                    "state": normalize(stateText),
                    "case_affected": int(affectedText) if affectedText.isdigit() else 0
                })
            except Exception as e:
                continue  # Skip incomplete row

        best_row = None
        best_case_count = -1

        for row_data in rows:

            if normalized_Legs == row_data["legs_data"] and normalized_state == row_data["state"]:
                if row_data["case_affected"] > best_case_count:
                    best_case_count = row_data["case_affected"]
                    best_row = row_data  # ✅ Set best row here

        if best_row is not None:
            caseAffectedRow = best_row["row_index"]
            caseAffectedCount = best_row["case_affected"]
            caseAffectedFound = True
        else:
            caseAffectedFound = False

    except Exception as e:
        errorBody += f"statLoop Error ({mNc}): {legsData} — {str(e)}<br>"

    return caseAffectedRow, caseAffectedFound, errorBody


