import win32com.client as win32
import os
import pythoncom

def sendEmail(errorBody):
    print("\ndispatching outlook for reports...")
    outlook = win32.Dispatch('outlook.application')
    mail = outlook.CreateItem(0)
    mail.To = os.environ.get("Email_Receiver")
    mail.Subject = 'Annots Uploading Error Cases'
    mail.HTMLBody = "Hi All,<br><br>Below are the list of error cases for this run:<br><br>" + errorBody + "<br><br>Thanks!<br>PLO Python Bot"
    mail.Send()

    mail = None
    outlook = None
    pythoncom.CoUninitialize()

