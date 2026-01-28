# def annotsSplit(mNcData):
#     import re

#     mNcYear = mNcVolume = mNcReport = mNcPage = ""

#     # Normalize spaces (replace non-breaking spaces)
#     mNcData = mNcData.replace("\u00A0", " ").strip()

#     # Remove "at ..." or anything after semicolon
#     mNcData = mNcData.split("at")[0].split(";")[0].strip()

#     # Split into parts
#     mNcSplit = list(filter(None, mNcData.split()))
#     if not mNcSplit:
#         return "", "", "", ""

#     # Clean the year: remove anything non-digit
#     mNcYearTemp = re.sub(r"[^\d]", "", mNcSplit[0])
#     mNcYear = mNcYearTemp

#     # Get the page (last token)
#     mNcPage = mNcSplit[-1].replace(";", "")

#     # Detect volume vs. no-volume formats
#     if len(mNcSplit) >= 3:
#         if mNcSplit[1].isdigit():
#             mNcVolume = mNcSplit[1]
#             mNcReport = " ".join(mNcSplit[2:-1])
#         else:
#             mNcReport = " ".join(mNcSplit[1:-1])

#     return mNcYear, mNcVolume, mNcReport.strip(), mNcPage
def annotsSplit(mNcData):
    import re

    mNcYear = mNcVolume = mNcReport = mNcPage = ""
    mNcData = mNcData.replace("\u00A0", " ").strip()
    
    mNcData = mNcData.split("at")[0].split(";")[0].strip()

    mNcSplit = []
    tokens = mNcData.split()
    i = 0
    while i < len(tokens):
        token = tokens[i]
        
        if i + 1 < len(tokens) and re.match(r"\(.*\)", tokens[i + 1]):
            token = token + " " + tokens[i + 1]
            i += 1
        mNcSplit.append(token)
        i += 1

    if not mNcSplit:
        return "", "", "", ""
    mNcYearTemp = re.sub(r"[^\d]", "", mNcSplit[0])
    mNcYear = mNcYearTemp
    mNcPage = mNcSplit[-1].replace(";", "")

    
    if len(mNcSplit) >= 3:
        if mNcSplit[1].isdigit():
            mNcVolume = mNcSplit[1]
            mNcReport = " ".join(mNcSplit[2:-1])
        else:
            mNcReport = " ".join(mNcSplit[1:-1])
    elif len(mNcSplit) == 2:
        mNcReport = mNcSplit[1]

    return mNcYear, mNcVolume, mNcReport.strip(), mNcPage
