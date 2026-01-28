import shutil
import os
import logging

def moveToFolder(uploadedFolder, excel, fileInput):
    logging.info("moving the file to folder...")
    #Get filename
    excelPath = os.path.basename(excel)
    #Path for upload
    oldPath = os.path.join(fileInput, excelPath)
    newPath = os.path.join(uploadedFolder, excelPath)
    #If file is not in the folder, move the file
    if os.path.isfile(newPath) == False:
        shutil.move(oldPath, uploadedFolder)
        print(("✅  " + excelPath + " is moved to folder...\n"))
    else:
        os.remove(newPath)
        shutil.move(oldPath, uploadedFolder)
        logging.warning("⚠️  " + excelPath + " is already in folder, replaced file...")
        print(("✅  " + excelPath + " is already in folder...\n✅  replaced file...\n"))