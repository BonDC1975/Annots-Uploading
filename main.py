from inputFiles import inputFiles
from AWSLogin import AWSLogin
from session import session
from caseInfo import caseInfo
from dataList import dataList
from legsInfo import legsInfo
from wordsPhrases import wordsPhrases
from sendEmail import sendEmail
from sendLogs import sendLogs
from pyxlsb import open_workbook
from moveToFolder import moveToFolder
from caseData import caseData
from selenium.webdriver.common.by import By
from pyxlsb import open_workbook as open_xlsb
from openpyxl import load_workbook as open_xlsx
import logging
import os
import traceback
import time
try:
    current_working_dir = os.getcwd()

    log_file_name = "projectlogs.log"
    log_file_path = os.path.join(current_working_dir, log_file_name)

    #Delete previous project logs
    #projectLogs = os.environ.get("Project_Logs")
    os.environ["Project_Logs"] = log_file_path
    print(f"Project_Logs: {log_file_path}")
    projectLogs = log_file_path

    os.remove(projectLogs)

    #Initialize logging events
    logging.basicConfig(level=logging.DEBUG,format="%(asctime)s %(levelname)s: %(message)s",datefmt="%Y-%m-%d %H:%M:%S",filename=projectLogs)
    #Get input files/data
    closeEvent, inputDict, fileInput = inputFiles() # , annotsUser, annotsPass
    #uploadedFolder = os.environ.get("Annots_Uploaded_Path")
    uploadedFolder = current_working_dir + "\\Uploaded"
    #missingCaseFolder = os.environ.get("Annots_Missing_Case_Path")
    missingCaseFolder = current_working_dir + "\\Missing_Case"

    def is_supported_excel(file_path):
        return file_path.endswith(('.xlsb', '.xlsx', '.xlsm'))

    if closeEvent == False:
        logging.info("preparing to login...")
        print("preparing to login...")

        # Start browser session
        driver = session()

        # Logging in to Casebase tool
        loginEvent = AWSLogin(driver)

        driver.set_window_position(-4000, -4000)

        try:
            if loginEvent:
                errorBody = ""

                for excel in inputDict.values():
                    ext = excel.lower()

                    if not ext.endswith(('.xlsb', '.xlsx', '.xlsm')):
                        print(f"⚠️ Skipping unsupported file format: {excel}")
                        continue

                    if not os.path.exists(excel):
                        print(f"❌ File does not exist: {excel}")
                        continue

                    try:
                        if excel.lower().endswith('.xlsb'):
                            with open_xlsb(excel) as wb:
                                caseInfoDict, legsDict, caseDict, wPDict = dataList(wb, format='xlsb')
                        else:
                            wb = open_xlsx(excel, data_only=True)
                            caseInfoDict, legsDict, caseDict, wPDict = dataList(wb, format='xlsx')

                        # Process main case
                        errorBody, mNc, mainCaseFound = caseInfo(caseInfoDict, errorBody, driver)

                        if mainCaseFound:
                            missingExcel = []

                            # Upload data
                            try:
                                errorBody, missingExcel, btnChooseCase, mainMnc = caseData(
                                    caseDict, errorBody, driver, mNc, missingExcel, excel
                                )
                            except Exception as e:
                                logging.error(f"Error in caseData for file: {excel}")
                                logging.error(str(e))
                                print(f"❌ Error in caseData for file: {excel}")
                                print(e)
                                print("file: main; error: There is an error that occurred. Kindly rerun the bot.")
                                
                            try:    
                                errorBody = legsInfo(mNc, legsDict, errorBody, driver, btnChooseCase, mainMnc)
                            except Exception as e:
                                logging.error(f"Error in legsInfo for file: {excel}")
                                logging.error(str(e))
                                print(f"❌ Error in legsInfo for file: {excel}")
                                print(e)
                                print("file: main; error: There is an error that occurred. Kindly rerun the bot.")
                                
                            try:       
                                errorBody = wordsPhrases(mNc, wPDict, errorBody, driver, btnChooseCase, mainMnc)
                            except Exception as e:
                                logging.error(f"Error in wordsPhrases for file: {excel}")
                                logging.error(str(e))
                                print(f"❌ Error in wordsPhrases for file: {excel}")
                                print(e)
                                print("file: main; error: There is an error that occurred. Kindly rerun the bot.")
                                

                            # Clear data
                            caseInfoDict.clear()
                            legsDict.clear()
                            caseDict.clear()
                            wPDict.clear()

                            driver.minimize_window()
                            driver.get("http://10.181.162.87/Casebaseau/Home/frmsearch?newsearch")

                            if (excel in missingExcel) or (mNc in errorBody):
                                print("\n⚠️ Move to missing case folder...")
                                moveToFolder(missingCaseFolder, excel, fileInput)
                            else:
                                print("\n✅ Move to uploaded folder...")
                                moveToFolder(uploadedFolder, excel, fileInput)

                        else:
                            driver.implicitly_wait(3)
                            driver.find_element(By.XPATH, '//td/input[@name="clear"]').click()
                            logging.error("Main case is not found. Kindly revisit excel file.")
                            print("❌ Main case is not found. Kindly revisit excel file.")
                            print("⚠️ Move to missing case folder...")
                            moveToFolder(missingCaseFolder, excel, fileInput)

                    except Exception as e:
                        logging.error(f"Error processing file: {excel}")
                        logging.error(str(e))
                        print(f"❌ Error processing file: {excel}")
                        print(e)
                        moveToFolder(missingCaseFolder, excel, fileInput)

                driver.quit()

        except Exception as e:
            logging.error("file: main; error: There is an error that occurred. Kindly rerun the bot.")
            logging.error(str(e))
            print("file: main; error: There is an error that occurred. Kindly rerun the bot.")
            print(e)


        # Final result reporting
        if errorBody != "":
            sendEmail(errorBody)
            print("📧 Sent error summary!")
        else:
            print("✅ errorBody is empty.")
        sendLogs(projectLogs)

    else:
        print("⚠️ No input data...")
except Exception as e:
    logging.error("file: main; error: There is an error that occurred. Kindly rerun the bot.")
    logging.error(str(e))
    logging.error(traceback.format_exc())  # Log the full traceback
    print(f"Error Found: {e}.")
    print(traceback.format_exc())  # Print the full traceback to the console
    time.sleep(5)
    

# Unable to Obtain driver for chrome