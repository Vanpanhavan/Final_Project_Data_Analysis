import pandas as pd
# Display implicit correlation between feature_variable and feature_variable or feature_variable and target_variable
import pingouin as pg

def eta_squared(data, group, value):
    return pg.anova(data=data, dv=value, between=group, detailed=True, effsize="n2").loc[0, 'n2']

def correlation(data, cols, corr_type, target_variable=None):
    if corr_type.lower() == "pearson":
        return data[cols].corr("pearson").style.background_gradient('hot')
    elif corr_type.lower() =="spearman":
        return data[cols].corr("spearman").style.background_gradient('hot')
    elif corr_type.lower() == "eta square":
        eta_square_corr = []
        for col in cols:
            eta_square_corr.append(eta_squared(data, target_variable, col))
        return pd.DataFrame(data={"Feature Column":cols, f"eta_square with {target_variable}": eta_square_corr,})

# Ex
# corr_obj = correlation(data, cols=['Age', 'RestingBP','Cholesterol'], corr_type="pearson")
# display(corr_obj)

# df = correlation(data, cols=['Age', 'RestingBP','Cholesterol'], corr_type="eta square", target_variable="HeartDisease")
# df