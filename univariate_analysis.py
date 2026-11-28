import math
import seaborn as sns
# matplotlib subplots
import matplotlib.pyplot as plt


# residual analysis
import numpy as np

# change data type
def change_dtype(data, cols, d_type):
    data = data.copy()
    data[cols] = data[cols].astype(d_type)
    return data

# graphical representation for quantitative and qualitative columns
def quantitative_representation(data, num_col, figsize):
    size = len(data.select_dtypes(include='number').columns)
    _, axes = plt.subplots(math.ceil(size/num_col), num_col, figsize=figsize, squeeze=False)

    row = 0
    column = 0

    for col in data.select_dtypes(include='number').columns:
        if column > (num_col-1):
            column = 0
            row = row + 1 
        sns.histplot(
            data=data,
            x = col,  
            ax = axes[row, column]
        )
        axes[row, column].set_title(col + " Histogram")
        axes[row, column].set_ylabel("Count")
        axes[row, column].set_xlabel(col)
        for container in axes[row, column].containers:
            axes[row, column].bar_label(container)
        column += 1

def qualitative_representation(data, num_col, figsize):
    size = len(data.select_dtypes(exclude='number').columns)
    _, axes = plt.subplots(math.ceil(size/num_col), num_col, figsize=figsize, squeeze=False)

    row = 0
    column = 0

    for col in data.select_dtypes(exclude='number').columns:
        if column > (num_col-1):
            column = 0
            row = row + 1 
        sns.countplot(
            data, 
            y=col, 
            stat = 'proportion',
            hue = col, 
            ax=axes[row, column]
        )

        # set x axis, y axis, title
        axes[row, column].set_title(col + " Bars") # set title
        axes[row, column].set_ylabel("Proportion") # set label of y axis
        axes[row, column].set_xlabel(col) # set label of x axis

        # set proportion for each bar
        for container in axes[row, column].containers:
              axes[row, column].bar_label(container, fmt='%.2f')
        column += 1

# Ex
# quantitative_representation(
#     data=data,
#     num_col=3,
#     figsize=(14,30)
# )
# qualitative_representation(
#     data=data,
#     num_col=3,
#     figsize=(14,30)
# )

# Boxplot representation
def boxplot_representation(data, num_col, figsize):
    size = len(data.select_dtypes(include='number').columns)
    _, axes = plt.subplots(math.ceil(size/num_col), num_col, figsize=figsize, squeeze=False)

    row = 0
    column = 0

    for col in data.select_dtypes(include='number').columns:
        if column > (num_col-1):
            column = 0
            row = row + 1 
        sns.boxplot(
            data=data,
            x = col,  
            ax = axes[row, column]
        )
        axes[row, column].set_title(col + " Box Plot")
        axes[row, column].set_xlabel(col)
        column += 1

# Ex
# boxplot_representation(
#     data=data,
#     num_col=3,
#     figsize=(14,14)
# )

