import win32com.client as win32
import os
import pythoncom

def sendLogs(projectLogs):
    print("\ndispatching outlook for logs...")
    outlook = win32.Dispatch('outlook.application')
    mail = outlook.CreateItem(0)
    mail.To = os.environ.get("Annots_Logs_Receiver")
    mail.Subject = 'Annots-Journals Uploading Logs'
    mail.Attachments.Add(projectLogs)
    mail.Send()
    mail = None
    outlook = None
    pythoncom.CoUninitialize()