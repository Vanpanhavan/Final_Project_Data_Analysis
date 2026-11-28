import math
import seaborn as sns
import plotly.express as px

# plotly subplots
import plotly.graph_objects as go
from plotly.subplots import make_subplots
# matplotlib subplots

# residual analysis
import numpy as np
# Relationship between Quan and Quan: Scatter plot
# hover points: use when data has a column represent distinct id/name for each row 
# color: use when data has a category column that can categorize each plot into different color
def scatterplot(data, x, y, hover_name=None, color=None, log_x_status=False, log_y_status=False):
    fig = px.scatter(data, 
                     x=x, 
                     y=y, 
                     hover_name=hover_name, 
                     color=color, 
                     opacity=0.7, 
                     log_x=log_x_status, 
                     log_y=log_y_status)
    fig.update_traces(marker=dict(size=5))
    fig.update_layout(height=350, width=500, title=f"Relationship between {x} vs {y}")
    return fig

# Ex:
# fig = scatterplot(
#     data=data,
#     x = "Age",
#     y = "Cholesterol",
#     hover_name="<col>", 
#     color="HeartDisease"
#     log_x_status=True, 
#     log_y_status=True
# )
# fig.show()


# Relationship between Quan and Qual: Conditional Boxplot
def conditional_boxplot(data, x, y, hover_name=None, color=None, log_x_status=False, log_y_status=False):
    ordered_data = (data
                    .groupby(x)[y]
                    .mean()
                    .sort_index(ascending=True)
                    .index)
    fig = px.box(data, 
                 x=y, 
                 y=x, 
                 hover_name=hover_name, 
                 color=color, 
                 category_orders={x: ordered_data}, 
                 log_x=log_x_status)
    fig.update_layout(title=f"Relationship between {x} vs {y}", height=300, width=450)
    return fig
def violin_plot(data, x, y, hover_name=None, color=None, log_x_status=False, log_y_status=False):
    ordered_data = (data
                    .groupby(x)[y]
                    .mean()
                    .sort_index(ascending=True)
                    .index)
    fig = px.violin(data, 
                    x=x, 
                    y=y, 
                    hover_name=hover_name, 
                    color=color, 
                    category_orders={x: ordered_data}, 
                    log_x=log_x_status)
    fig.update_layout(title=f"Relationship between {x} vs {y}", height=300, width=450)
    return fig

# Ex:
# fig = conditional_boxplot/violin_plot(
#     data=data,
#     x = "Age",
#     y = "HeartDisease",
#     hover_name="<col>", 
#     color="HeartDisease",
#     log_x_status=True
# )
# fig.show()

# Relationship between Quan and Quan: Group bar plot
def group_bar_plot(data, x, y, hover_name=None, color=None, log_x_status=False, log_y_status=False):
    fig = px.histogram(
        data,
        x = x,
        color=y,
        hover_name=hover_name,
        barmode='group',
        barnorm='percent')
    return fig

# Ex:
# fig = group_bar_plot(
#     data=data,
#     x = "ST_Slope",
#     y = "HeartDisease"
# )
# fig.show()

# Study Relationship with target variables
def create_subplots(data, target_variable, feature_variable, graph_type, num_col, title, size, hover_name=None, color=None, log_x_status=False, log_y_status=False):
    fig = make_subplots(
    rows=math.ceil(len(feature_variable)/num_col),
    cols=num_col,
    subplot_titles=[
    f"{col} vs {target_variable}"
    for col in feature_variable
    ]
    )
    column = 1
    row = 1

    for col in feature_variable:
        if column > num_col:
            column = 1
            row = row + 1 
        plot_methods = {
            "scatterplot": scatterplot,
            "conditional_boxplot": conditional_boxplot,
            "violin_plot": violin_plot,
            "group_bar_plot": group_bar_plot
        }
        figure = plot_methods[graph_type](data=data, 
                                          x=target_variable, 
                                          y=col, 
                                          hover_name=hover_name, 
                                          color=color, 
                                          log_x_status=log_x_status, 
                                          log_y_status=log_y_status)
        for trace in figure.data:
            fig.add_trace(trace, row=row, col=column)
        column += 1
    fig.update_layout(
            title_text=title,
            width=size[0],
            height=size[0])

    fig.show()


# Ex:
# create_subplots(data, 
#                 target_variable="HeartDisease", 
#                 feature_variable=data.select_dtypes(include="number").columns, 
#                 graph_type="conditional_boxplot", 
#                 num_col=3,
#                 title="Heart Disease EDA", 
#                 size=(1000,500)
#                 )

# study evolution for specific

# Use symbol when you want to compare evolution of specific id/name, for example: countries_name, student_id, student_name, product_name, etc. 
# represent evolution of {symbol: product_name} base on {y: sell_quantity} 
# Not used symbol = single line
# represent evolution of {y:overall_sell_quantity}
def time_series(data, year, y, symbol=None, color=None):
    fig = px.line(data_frame = data, 
                  x=year, 
                  y=y,
                  symbol=symbol, 
                  color=color,
                  title=f"{y} evolution of {symbol}")
    fig.update_layout(height=1000, width=1000)
    return fig

# Use when you want to aggregate y data by [mean, median, mode, etc] first before compare evolution of each category, for example: continent, class, mart_name
# represent evolution of {hue_categories: mart_name} base on {method_of_aggregate} of {y: sell_quantity}
def time_series_sns(data, year, y, hue_categories, method_of_aggregate, hue_order=None):
    sns.lineplot(
        data = data,
        x = year,
        y = y,
        hue=hue_categories,
        hue_order=hue_order,
        estimator=method_of_aggregate,
        style=hue_categories,
        markers=True, 
        dashes=False,
    )

# Ex
# fig = time_series(data=data,
#             x="year",
#             y="unemployment_rate",
#             symbol="countries",
#             color="countries",
#             )
# fig.show()

# time_series_sns(data=data,
#                 x="year",
#                 y="sell_quantity",
#                 hue_categories="mart_name",
#                 method_of_aggregate="sum",
#                 hue_order=["Lucky", "7eleven", "Tela"]
# )