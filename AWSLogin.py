import logging
import win32com.client as win32
from selenium.webdriver.common.by import By
import time

#def AWSLogin(driver, annotsUser, annotsPass):
def AWSLogin(driver):
    logging.info("opening browser...")
    print("opening browser...")
    
    driver.get("http://10.181.162.87/Casebaseau/Home/frmsearch")
    #Initiate waiting loop and initialize login event
    limitCounter = 5
    loopCounter = 0
    loginEvent = False
    driver.implicitly_wait(10)
    while loopCounter < limitCounter:
        try:
            #Login to casebase tool
            logging.info("waiting for user to finish logging in...")
            print("waiting for user to finish logging in...")
            driver.minimize_window()
            if driver.find_element(By.XPATH, '/html/body/form/table[3]').is_displayed() == True:
                driver.implicitly_wait(10)
                logging.info("user already signed in...")
                print("user already signed in...")
                loginEvent = True
                
                break
            else:
                time.sleep(10)
                loginEvent = False
                loopCounter += 1
        except Exception:
            logging.warning(Exception)
            print("user is still not logged in...")
            #User waiting time for log in
            time.sleep(10)
            loginEvent = False
            loopCounter +=1
    else:
        #tool is not responding, stop run
        loginEvent = False
        logging.error("Case Base is not responding...")
        print("Case Base is not responding...")

    return loginEvent