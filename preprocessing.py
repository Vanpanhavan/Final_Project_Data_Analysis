import math
import pandas as pd
import seaborn as sns
# matplotlib subplots
import matplotlib.pyplot as plt

# remove invalid data
def remove_invalid (data, valid_condition):
    data = data.copy()
    data = data.query(valid_condition)
    return data

# Ex
# data =  remove_invalid(data, "Age > 30")
# data

# Missing percentage
def na_percentage(data):
    na_list =[]
    row = data.shape[0]
    for i in data.columns:
        na_list.append((data[i].isna().sum().item()*100)/row)

    na_dict = {"na_percentage":na_list}

    return pd.DataFrame(data=na_dict, index=data.columns)

# Ex
# na_percentage(data)
# na_percentage(data.dropna())

# Study affected feature after dropping data
def bef_and_aft_data_representation(data_bef, data_aft, num_col, figsize):
    quant_size = len(data_bef.select_dtypes(include='number').columns)
    qual_size = len(data_bef.select_dtypes(exclude='number').columns)
    _, axes = plt.subplots(2*math.ceil(quant_size/num_col) + 2*math.ceil(qual_size/num_col), num_col, figsize=figsize, squeeze=False)

    row = 0
    column = 0

    for col in data_bef.select_dtypes(include='number').columns:
        if column > (num_col -1):
            column = 0
            row = row + 2 
        sns.histplot(
            data=data_bef,
            x = col,  
            ax = axes[row, column]
        )
        column += 1

    row = 1
    column = 0

    for col in data_aft.select_dtypes(include='number').columns:
        if column > (num_col -1):
            column = 0
            row = row + 2 
        sns.histplot(
            data=data_aft,
            x = col,  
            color="Red",
            ax = axes[row, column]
        )
        column += 1


    row = 2*math.ceil(quant_size/num_col) + 1
    column = 0

    for col in data_bef.select_dtypes(include='object').columns:
        if column > (num_col -1):
            column = 0
            row = row + 2
        sns.countplot(
            data=data_bef,
            x = col,  
            ax = axes[row, column]
        )
        column += 1

    row = 2*math.ceil(quant_size/num_col)
    column = 0

    for col in data_aft.select_dtypes(include='object').columns:
        if column > (num_col -1):
            column = 0
            row = row + 2
        sns.countplot(
            data=data_aft,
            x = col,  
            color="Red",
            ax = axes[row, column]
        )
        column += 1

# Ex
# bef_and_aft_data_representation(
#     data_bef=data.drop_duplicates(),
#     data_aft=data.dropna(),
#     num_col=3,
#     figsize=(14,30)
# )

# drop column
def drop_column(data, cols):
    data = data.copy()
    data = data.drop(columns=cols)
    return data

# Ex
# data = drop_column(data, ["Age", "Cholesterol"])

# impute a columns' na with a value by filter from most affected columns and "method: mean, median" 
def impute_na_columns(data, na_col, affected_col_conditions, method):
    data = data.copy()
    data_filter = data.copy()
    for condition in affected_col_conditions:
        data_filter = data_filter.query(condition)
    value = getattr(data_filter[na_col].dropna(), method)() # getattr(object, function name)(<parameter>)
    if method == "mode":
        value = value.iloc[0]
    data[na_col] = data[na_col].fillna(value)
    return data

# Ex
# data = impute_na_columns(
#     data=data,
#     na_col="Cholesterol",
#     affected_col_conditions="Age > 50",
#     method = "median"
# )

# drop entire na row
def drop_na(data):
    data = data.copy()
    data = data.dropna()
    return data

# Ex
# data = drop_na(data)