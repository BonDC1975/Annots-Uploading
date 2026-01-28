import PySimpleGUI as sg
import os
import logging

def inputFiles():
    logging.info("starting run...")
    print("starting run...")
    logging.info("opening folder browser...")
    print("opening folder browser...")
    #Set theme and layout of input gui
    sg.theme("DarkTeal2")
    
    layout = [
             [sg.T("")], [sg.Text("Choose folder input: "), sg.Input(), sg.FolderBrowse(key="inputFolder")], 
            #  [sg.T("")], [sg.Text("CASEBASE CREDENTIALS")], [sg.Text("Username: "), sg.Input(key='annotsUser', size=(20,1))], 
            #  [sg.Text("Password: "), sg.Input(key='annotsPass', password_char='*', size=(20,1))], [sg.T("")], 
             [sg.Button("Submit"), sg.Button("Close")], [sg.T("")]
             ]
    
    window = sg.Window('My Folder Browser', layout, size=(600,125))
    #Read and store input files/data
    while True:
        event, values = window.read()
        fileInput = values["inputFolder"]
      
        inputDict = {}
        #If input gui is closed, declare no input data
        if event == sg.WIN_CLOSED or event=="Close":
            logging.info("folder browser closed...")
            print("folder browser closed...")
            closeEvent = True
            window.close()
        #If input gui is submitted, store necessary data in dictionary
        elif event == "Submit":
            logging.info("reading input data...")
            print("reading input data...")
            closeEvent = False
            window.close()
            index = 0
            #Scanning and storing in a dictionary each file path
            with os.scandir(fileInput) as entries:
                for entry in entries:
                    if entry.is_file():
                        filename = entry.name.lower()
                        if filename.endswith(('.xlsb', '.xlsx', '.xlsm')) and not filename.startswith('~$'):
                            inputDict[index] = entry.path
                            index += 1
                        else:
                            print(f"⏩ Skipping unsupported or temp file: {entry.name}")

            
        return closeEvent, inputDict, fileInput #, annotsUser, annotsPass
    