import pandas as pd

def extract_final_column_E(caseDict):
    finalColE = []

    for row_data in caseDict:
        if not isinstance(row_data, list):
            continue  # skip if the row isn't a list

        valueE = row_data[4] if len(row_data) > 4 else ''
        valueF = row_data[5] if len(row_data) > 5 else ''

        # Clean up values
        valueE = '' if pd.isna(valueE) or valueE is None else str(valueE).replace('\xa0', ' ').strip()
        valueF = '' if pd.isna(valueF) or valueF is None else str(valueF).replace('\xa0', ' ').strip()

        finalColE.append(valueE if valueE else valueF)

    return finalColE

