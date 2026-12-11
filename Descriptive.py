import pandas as pd


class Descriptive:
    def __init__(self):
        pass

    def segreQuanQual(self, dataset):
        quantative = []
        qualtative = []

        for i in dataset.columns:
            if pd.api.types.is_numeric_dtype(dataset[i]):
                quantative.append(i)
            else:
                qualtative.append(i)

        print("The Quantitative Data:", quantative)
        print("The Qualtitative Data", qualtative)
        return quantative, qualtative

    def descriptive_Analysis(self, dataset, quantative):
        rows = ["Null_count", "NonNull_count", "Total_Count", "Mean", "Median",
                "Mode", "Std", "Min", "Q1:25%", "Q2:50%", "Q3:75%", "Q4:100%",
                "IQR", "1.5Rule", "Lesser", "Greater"]
        des_data = pd.DataFrame(index=rows, columns=quantative, dtype=float)

        for i in quantative:
            desc = dataset[i].describe()
            des_data.loc["Null_count", i] = dataset[i].isnull().sum()
            des_data.loc["NonNull_count", i] = dataset[i].count()
            des_data.loc["Total_Count", i] = len(dataset[i])
            des_data.loc["Mean", i] = dataset[i].mean()
            des_data.loc["Median", i] = dataset[i].median()
            des_data.loc["Mode", i] = dataset[i].mode()[0]
            des_data.loc["Std", i] = desc["std"]
            des_data.loc["Min", i] = desc["min"]
            des_data.loc["Q1:25%", i] = desc["25%"]
            des_data.loc["Q2:50%", i] = desc["50%"]
            des_data.loc["Q3:75%", i] = desc["75%"]
            des_data.loc["Q4:100%", i] = desc["max"]
            des_data.loc["IQR", i] = desc["75%"] - desc["25%"]
            des_data.loc["1.5Rule", i] = 1.5 * des_data.loc["IQR", i]
            des_data.loc["Lesser", i] = desc["25%"] - des_data.loc["1.5Rule", i]
            des_data.loc["Greater", i] = desc["75%"] + des_data.loc["1.5Rule", i]
        return des_data

    def outliercolumn(self, quantative, des_data):
        lesser = []
        greater = []

        for i in quantative:
            if des_data.loc["Lesser", i] > des_data.loc["Min", i]:
                lesser.append(i)
            if des_data.loc["Greater", i] < des_data.loc["Q4:100%", i]:
                greater.append(i)

        print("Lesser Range", lesser)
        print("Greater Range", greater)
        return lesser, greater

    def changeoutlier(self, dataset, des_data, lesser, greater):
        dataset = dataset.copy()  # don't modify the caller's data in place
        for i in lesser:
            dataset.loc[dataset[i] < des_data.loc["Lesser", i], i] = des_data.loc["Lesser", i]
        for j in greater:
            dataset.loc[dataset[j] > des_data.loc["Greater", j], j] = des_data.loc["Greater", j]
        return dataset  # return the cleaned data, not des_data
