# def handlerPage(driver, mainPage):
#     driver.minimize_window()
#     for handle in driver.window_handles: 
#         if handle != mainPage: 
#             casePage = handle
#     driver.implicitly_wait(30)
#     return casePage
from selenium.webdriver.edge.options import Options
from selenium import webdriver

def handlerPage(driver, mainPage):
    driver.minimize_window()
    driver.set_window_position(-4000, -4000)
    # Debug: Print out the current window handles
    #print("Current window handles:", driver.window_handles)
    
    casePage = None  # Initialize casePage to None to avoid UnboundLocalError
    
    # Check if there are multiple window handles
    for handle in driver.window_handles:
        if handle != mainPage:
            casePage = handle 
  
    
    # Ensure casePage is set, otherwise raise an informative error
    if casePage is None:
        raise ValueError("❌ No new window found or search case button is disabled.")
    
    driver.implicitly_wait(30)
    return casePage

