def dataList(wb, format):
    caseInfoDict = []
    legsDict = []
    caseDict = []
    wPDict = []
    #data entry for main case
    with wb.get_sheet(1) as caseInfoList:
        for row in caseInfoList.rows():
            caseInfoDict.append([item.v for item in row])
    #data entry for legislations
    with wb.get_sheet(2) as legsInfoList:
        for row in legsInfoList.rows():
            legsDict.append([item.v for item in row])
    #data entry for cases
    with wb.get_sheet(3) as caseDataList:
        for row in caseDataList.rows():
            caseDict.append([item.v for item in row])
    #data entry for words and phrases
    with wb.get_sheet(4) as wPInfoList:
        for row in wPInfoList.rows():
            wPDict.append([item.v for item in row])
    
    return caseInfoDict, legsDict, caseDict, wPDict