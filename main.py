import zipfile
import os
from google.colab import files
from google.colab import drive
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy.stats import skew, kurtosis
from statsmodels.graphics.gofplots import qqplot
path="/content/fatalities_isr_pse_conflict_2000_to_2023.csv"
data=pd.read_csv(path)
'event_location_district', 'event_location_region', 'date_of_death',
'gender', 'took_part_in_the_hostilities', 'place_of_residence',
'place_of_residence_district', 'type_of_injury', 'ammunition',
'killed_by', 'notes'],
dtype='object')
# Column                   Non-Null Count Dtype
missing_percentage = (data.isnull().sum().sort_values(ascending = False)/len(data))*100
'Amru Ramadan Hassan Abu Daqah               1
# Calculate basic descriptive statistics for the "age" column
mean_age = data['age'].mean()
median_age = data['age'].median()
std_age = data['age'].std()
mode_age = data['age'].mode().values[0]
variance_age = data['age'].var()
print(f"Mean Age: {mean_age}")
print(f"Median Age: {median_age}")
print(f"Mode Age: {mode_age}")
print(f"Standard Deviation of Age: {std_age}")
print(f"Variance: {variance_age}")
print("Range: ", data['age'].min()," to ", data['age'].max())
skewness = skew(data['age'])
kurt = kurtosis(data['age'])
print(f"Skewness: {skewness}")
print(f"Kurtosis: {kurt}")
percentiles = np.percentile(data['age'], [25, 50, 75])
print(f"25th Percentile: {percentiles[0]}")
print(f"50th Percentile (Median): {percentiles[1]}")
print(f"75th Percentile: {percentiles[2]}\n")
Q1 = data['age'].quantile(0.25)
Q3 = data['age'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = data[(data['age'] < lower_bound) | (data['age'] > upper_bound)]
print(f"Outliers: {outliers}\n")
edgecolor='black')
# Calculate the total number of casualties by gender
gender_casualties = data['gender'].value_counts()
print(gender_casualties)
gender_percentage = data['gender'].value_counts(normalize=True)
mode_gender = data['gender'].mode().values[0]
print(f"Gender Percentage: {gender_percentage}")
print(f"Mode Gender: {mode_gender}")
# Calculate the proportion of events where individuals "took_part_in_the_hostilities"
hostilities_proportion =
print(hostilities_proportion)
hostilities_percentage =
mode_hostilities = data['took_part_in_the_hostilities'].mode().values[0]
print(f"Hostilities Percentage: {hostilities_percentage}")
print(f"Mode Hostilities: {mode_hostilities}")
y=data['citizenship'].value_counts().values)
citizenship_counts = data['citizenship'].value_counts()
print(citizenship_counts)
citizenship_percentage = data['citizenship'].value_counts(normalize=True)
mode_citizenship = data['citizenship'].mode().values[0]
print(f"Citizenship Percentage: {citizenship_percentage}")
print(f"Mode Citizenship: {mode_citizenship}")
location_counts = data['event_location_region'].value_counts()
print(location_counts)
region_percentage = data['event_location_region'].value_counts(normalize=True)
mode_region = data['event_location_region'].mode().values[0]
print(f"Region Percentage: {region_percentage}")
print(f"Mode Region: {mode_region}")
data['date_of_event'] = pd.to_datetime(data['date_of_event'])
data['event_month'] = data['date_of_event'].dt.month
'Dec'])
mean_date = data['date_of_event'].mean()
median_date = data['date_of_event'].median()
mode_date = data['date_of_event'].mode().values[0]
date_range_start = data['date_of_event'].min()
date_range_end = data['date_of_event'].max()
print(f"Mean Date: {mean_date}")
print(f"Median Date: {median_date}")
print(f"Mode Date: {mode_date}")
print(f"Date Range: {date_range_start} to {date_range_end}")
event_counts = data['date_of_event'].value_counts()
print(event_counts)
data['day_of_week'] = data['date_of_event'].dt.day_name()
day_of_week_counts = data['day_of_week'].value_counts()
print(data['day_of_week'])
# Count the number of events that occurred on each date
eventdeath_counts = data['date_of_death'].value_counts()
print(eventdeath_counts)
data['date_of_death'] = pd.to_datetime(data['date_of_death'])
data['deathevent_month'] = data['date_of_death'].dt.month
# Create a count plot for the months
'Dec'])
data['day_of_week_death'] = data['date_of_death'].dt.day_name()
day_of_week_counts_death = data['day_of_week_death'].value_counts()
data['year_death'] = data['date_of_death'].dt.year
year_counts = data['year_death'].value_counts()
print(year_counts)
data['year_event'] = data['date_of_event'].dt.year
year_counts = data['year_event'].value_counts()
print(year_counts)
min_year = year_counts.idxmin()
max_year = year_counts.idxmax()
print(f"Notable Year with the Fewest Deaths: {min_year}")
print(f"Notable Year with the Most Deaths: {max_year}")
injury_percentage = data['type_of_injury'].value_counts(normalize=True)
mode_injury = data['type_of_injury'].mode().values[0]
print(f"Injury Type Percentage: {injury_percentage}")
print(f"Mode Injury Type: {mode_injury}")
injury_counts = data['type_of_injury'].value_counts()
print(injury_counts)
district_counts = data['place_of_residence_district'].value_counts()
print(district_counts)
district_percentage = data['place_of_residence_district'].value_counts(normalize=True)
mode_district = data['place_of_residence_district'].mode().values[0]
print(f"District Percentage: {district_percentage}")
print(f"Mode District: {mode_district}")
ammunition_percentage = data['ammunition'].value_counts(normalize=True)
mode_ammunition = data['ammunition'].mode().values[0]
print(f"Ammunition Type Percentage: {ammunition_percentage}")
print(f"Mode Ammunition Type: {mode_ammunition}")
ammunition_counts = data['ammunition'].value_counts()
age_by_gender = data.groupby('gender')['age'].describe()
print(age_by_gender)
# Specify the columns for plotting
columns_to_plot = ['year_event', 'year_death','citizenship',
'event_location_district','place_of_residence_district']
for column in columns_to_plot:
if data[column].dtype == 'object':
# For categorical data, create a bar chart
else:
# For numerical data, create a scatter plot
# box plot to visualize the age distribution by type of injury
# box plot to visualize the age distribution by "killed by" category
# box plot to visualize the age distribution by "took part in hostilities" category
# Examine the geographic distribution of events involving Palestinian and Israeli citizens
location_counts_by_citizenship =
print(location_counts_by_citizenship)
# Calculate the count of events in different regions by citizenship
location_counts_by_citizenship = data.groupby(['citizenship',
'event_location_region']).size().reset_index(name='count')
data=location_counts_by_citizenship)
# Create a clustered bar plot to visualize "citizenship" vs "gender"
death_counts = data.groupby(['citizenship',
'deathevent_month']).size().reset_index(name='count')
print(death_counts)
# Create a grouped bar plot to visualize "type_of_injury" vs "death_month"
data['date_of_death'] = pd.to_datetime(data['date_of_death'])
data['date_of_event'] = pd.to_datetime(data['date_of_event'])
deaths_on_event_day = data[data['date_of_death'].dt.date ==
data['date_of_event'].dt.date]
count_deaths_on_event_day = len(deaths_on_event_day)
print(f"Number of people who died on the same day as the event:
{count_deaths_on_event_day}")
count_no_deaths_on_event_day = len(data)- count_deaths_on_event_day
print(f"Number of people who did NOT die on the same day as the event:
{count_no_deaths_on_event_day}")
from mpl_toolkits.mplot3d import Axes3D
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
'Israeli'])
from scipy.stats import chi2_contingency
observed_data = pd.crosstab(index=data['type_of_injury'], columns=data['ammunition'])
initial_chi2, initial_p, _, _ = chi2_contingency(observed_data)
killed_by_groups = data['killed_by'].unique()
results = []
for killed_by in killed_by_groups:
subgroup_data = data[data['killed_by'] == killed_by]
if len(subgroup_data) >= 2:
observed_data_subgroup = pd.crosstab(index=subgroup_data['type_of_injury'],
columns=subgroup_data['ammunition'])
chi2, p, _, _ = chi2_contingency(observed_data_subgroup)
results_df = pd.DataFrame(results)
print("Initial Chi-Squared Statistic:", initial_chi2)
print("Chi-Squared Statistics within 'Killed By' Subgroups:")
print(results_df)
if all(results_df['P-value'] >= 0.05):
print("No Simpson's Paradox detected. Associations are consistent across 'Killed By'
subgroups.")
else:
print("Simpson's Paradox may be present. Associations change within 'Killed By'
subgroups.")
from scipy.stats import chi2_contingency
observed_data = pd.crosstab(index=data['year_death'], columns=data['killed_by'])
initial_chi2, initial_p, _, _ = chi2_contingency(observed_data)
print("Initial Chi-Squared Statistic:", initial_chi2)
event_location_groups = data['event_location'].unique()
results = []
for event_location in event_location_groups:
subgroup_data = data[data['event_location'] == event_location]
observed_data_subgroup = pd.crosstab(index=[subgroup_data['year_death'],
subgroup_data['killed_by']], columns=subgroup_data['event_location'])
chi2_subgroup, p_subgroup, _, _ = chi2_contingency(observed_data_subgroup)
chi2_subgroup, 'P-value': p_subgroup})
print("Chi-Squared Statistics within 'Event Location' Subgroups:")
for result in results:
print(f"Event Location: {result['Event Location']}, Chi-Squared Statistic:
{result['Chi-Squared Statistic']}, P-value: {result['P-value']}")
alpha = 0.05
if all(result['P-value'] >= alpha for result in results):
print("No Simpson's Paradox detected. Associations are consistent across 'Event
Location' subgroups.")
else:
print("Simpson's Paradox may be present. Associations change within 'Event
Location' subgroups.")
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.feature_selection import SelectFromModel
from mlxtend.feature_selection import SequentialFeatureSelector
import numpy as np
from sklearn import metrics
from sklearn.model_selection import train_test_split
deathevent_month_mode = data['deathevent_month'].mode()[0]
day_of_week_death_mode = data['day_of_week_death'].mode()[0]
year_death_mode = data['year_death'].mode()[0]
df=
from sklearn.preprocessing import LabelEncoder
# Initialize LabelEncoder
label_encoder = LabelEncoder()
# Apply LabelEncoder to each categorical column
df['age'] = label_encoder.fit_transform(df['age'])
df['citizenship'] = label_encoder.fit_transform(df['citizenship'])
df['event_location_district'] =
df['gender'] = label_encoder.fit_transform(df['gender'])
df['took_part_in_the_hostilities'] =
df['place_of_residence_district'] =
df['type_of_injury'] = label_encoder.fit_transform(df['type_of_injury'])
df['ammunition'] = label_encoder.fit_transform(df['ammunition'])
df['killed_by'] = label_encoder.fit_transform(df['killed_by'])
df['event_month'] = label_encoder.fit_transform(df['event_month'])
df['day_of_week'] = label_encoder.fit_transform(df['day_of_week'])
df['deathevent_month'] = label_encoder.fit_transform(df['deathevent_month'])
df['day_of_week_death'] = label_encoder.fit_transform(df['day_of_week_death'])
df['year_death'] = label_encoder.fit_transform(df['year_death'])
df['year_event'] = label_encoder.fit_transform(df['year_event'])
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
X=df[['citizenship','killed_by','place_of_residence_district','year_death','type_of_inj
ury','ammunition']]
y = df['event_location_district']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,
random_state=42)
model = RandomForestClassifier()
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2f}")
import pandas as pd
from sklearn.feature_selection import mutual_info_classif
import matplotlib.pyplot as plt
columns_to_exclude = ['event_location_district']
X = df.drop(columns=columns_to_exclude)
y = df['event_location_district']
importance = mutual_info_classif(X, y)
feat_importance = pd.Series(importance, index=X.columns)
sorted_feat_importance = feat_importance.sort_values(ascending=False)
print("Feature Importance based on Mutual Information (Excluding
'event_location_district'):")
print(sorted_feat_importance)
'event_location_district'):
X=df[['place_of_residence_district','year_event','year_death','killed_by','type_of_i
njury','ammunition']]
y = df['event_location_district']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,
random_state=42)
model = RandomForestClassifier()
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2f}")
X2 =
Y2 = data['event_location_district']
logistic = LogisticRegression(C=1, penalty="l1",solver="liblinear", random_state
=7).fit(X2,Y2)
model1= SelectFromModel(logistic,prefit=True)
X_new= model1.transform(X2)
feature_idx = model1.get_support()
feature_name = X2.columns[feature_idx]
print(feature_name)
'place_of_residence_district', 'type_of_injury', 'ammunition',
'killed_by', 'event_month', 'day_of_week', 'deathevent_month',
'day_of_week_death', 'year_death', 'year_event'],
dtype='object')
x2 = df[['age', 'citizenship', 'gender', 'took_part_in_the_hostilities',
'place_of_residence_district', 'type_of_injury', 'ammunition',
'killed_by', 'event_month', 'day_of_week', 'deathevent_month',
'day_of_week_death', 'year_death', 'year_event']]
y2 = df['event_location_district']
model2 = RandomForestClassifier(n_estimators=600)
x_train, x_test, y_train, y_test= train_test_split(x2, y2, test_size= 0.25,
random_state=0)
y_pred=model2.predict(x_test)
print("ACCURACY OF THE MODEL WITH EMBEDDED METHOD:
",metrics.accuracy_score(y_test, y_pred))
importances2 = model.feature_importances_
print(importances2)
from mlxtend.feature_selection import ExhaustiveFeatureSelector
from sklearn.ensemble import RandomForestClassifier
X_efs =
Y_efs = data['event_location_district']
efs =ExhaustiveFeatureSelector (RandomForestClassifier(), min_features=4,
max_features=8, scoring ='roc_auc',cv=2)
efs= efs.fit(X_efs, Y_efs)
selected_features =X_train.columns [list (efs.best_idx_)]
print(selected_features)
print (efs.best_score_)
X_filter = df[features]
Y_filter = df['event_location_district']
X_train, X_test, y_train, y_test = train_test_split(X_filter, y, test_size=0.25,
random_state=42)
model4 = RandomForestClassifier(n_estimators=600)
y_pred = model4.predict(X_test)
accuracy = metrics.accuracy_score(y_test, y_pred)
print('ACCURACY OF THE MODEL WITH WRAPPER METHOD:',accuracy)
from pandas import datetime
from matplotlib import pyplot
from pandas.plotting import autocorrelation_plot
from statsmodels.tsa.arima_model import ARIMA
from datetime import datetime
date_obj = datetime.strptime(x, '%m/%d/%Y')
return date_obj.strftime('%Y%m%d')
to_use_series = data[["date_of_death", "ammunition"]]
to_use_series['Year'] = to_use_series['date_of_death'].dt.year
# Group the data by year, ammunition type, and count the occurrences
yearly_ammunition_counts = to_use_series.groupby(['Year',
'ammunition']).size().unstack().fillna(0)
top_2_ammunitions = ammunition_counts.head(2).index
filtered_to_use_series =
yearly_ammunition_counts = filtered_to_use_series.groupby(['Year',
'ammunition']).size().unstack().fillna(0)
for ammunition_type in top_2_ammunitions:
to_use_series['Year'] = to_use_series['date_of_death'].dt.year
from pandas.plotting import autocorrelation_plot
top_2_ammunitions = ammunition_counts.head(2).index
for ammunition_type in top_2_ammunitions:
filtered_data = to_use_series[to_use_series['ammunition'] == ammunition_type]
autocorrelation_plot(filtered_data['Year'])
import statsmodels.api as sm
# Group data by year and ammunition type and count occurrences
count_data = to_use_series.groupby(['Year', 'ammunition']).size().unstack().fillna(0)
# Perform Poisson regression
for ammunition_type in top_2_ammunitions:
count_series = count_data[ammunition_type]
poisson_model = sm.GLM(count_series, sm.add_constant(count_series.index),
family=sm.families.Poisson())
poisson_results = poisson_model.fit()
print(f"Summary for {ammunition_type}:")
print(poisson_results.summary())
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt
top_2_ammunitions = ammunition_counts.head(2).index
for ammunition_type in top_2_ammunitions:
filtered_data = to_use_series[to_use_series['ammunition'] == ammunition_type]
yearly_counts = filtered_data.groupby('Year').size()
# Fit ARIMA model
model = ARIMA(yearly_counts, order=(5, 1, 0))
model_fit = model.fit()
print(f"Summary for {ammunition_type}:")
print(model_fit.summary())
# Plot the residuals
residuals = pd.DataFrame(model_fit.resid)
# Plot the kernel density estimate (KDE) of residuals
# Print a summary of residuals
print(f"Residuals summary for {ammunition_type}:")
print(residuals.describe())
import matplotlib.pyplot as plt
top_2_ammunitions = ammunition_counts.head(2).index
for ammunition_type in top_2_ammunitions:
filtered_data = to_use_series[(to_use_series['ammunition'] == ammunition_type) &
(to_use_series['Year'] >= 2000)]
yearly_counts = filtered_data.groupby('Year').size()
# Calculate the rolling mean and rolling standard deviation with a 7-day window
rolling_mean = yearly_counts.rolling(7).mean()
rolling_std = yearly_counts.rolling(7).std()
from 2000)')
from statsmodels.tsa.stattools import adfuller
top_2_ammunitions = ammunition_counts.head(2).index
for ammunition_type in top_2_ammunitions:
filtered_data = to_use_series[to_use_series['ammunition'] == ammunition_type]
# Perform the ADF test
adft = adfuller(filtered_data['Year'], autolag="AIC")
output_df = pd.DataFrame({
"Values": [adft[0], adft[1], adft[2], adft[3], adft[4]['1%'], adft[4]['5%'], adft[4]['10%']],
"Metric": ["Test Statistics", "p-value", "No. of lags used", "Number of observations
used",
"Critical value (1%)", "Critical value (5%)", "Critical value (10%)"]
})
print(f"ADF Test Results for {ammunition_type}:")
print(output_df)
top_2_ammunitions = ammunition_counts.head(2).index
for ammunition_type in top_2_ammunitions:
filtered_data = to_use_series[to_use_series['ammunition'] == ammunition_type]
print(f"Autocorrelation for {ammunition_type}:")
for lag in lags:
autocorrelation = filtered_data['Year'].autocorr(lag=lag)
print(f"{lag}-Month Lag: {autocorrelation}")
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.seasonal import seasonal_decompose
top_2_ammunitions = ammunition_counts.head(2).index
for ammunition_type in top_2_ammunitions:
filtered_data = to_use_series[to_use_series['ammunition'] == ammunition_type]
decompose = seasonal_decompose(filtered_data['Year'], model='additive', period=7)
contingency_table = pd.crosstab(data['event_location_region'],
data['took_part_in_the_hostilities'])
chi2, p, _, _ = stats.chi2_contingency(contingency_table)
alpha = 0.05
print("Chi-Square Statistic:", chi2)
print("P-value:", p)
if p < alpha:
print("Reject the null hypothesis: There is a significant association between event
location region and taking part in hostilities.")
else:
print("Accept the null hypothesis: There is no significant association between event
location region and taking part in hostilities.")
hostilities = data[data['took_part_in_the_hostilities'] == 'Yes']['age']
no_hostilities = data[data['took_part_in_the_hostilities'] == 'No']['age']
# Perform a t-test for independent samples
t_statistic, p_value = stats.ttest_ind(hostilities, no_hostilities, equal_var=False)
alpha = 0.05
print("T-statistic:", t_statistic)
print("P-value:", p_value)
if p_value < alpha:
print("Reject the null hypothesis: There is a significant difference in the age between
those who took part in hostilities and those who did not.")
else:
print("Fail to reject the null hypothesis: There is no significant difference in the age
between those who took part in hostilities and those who did not.")
result = stats.kruskal(
*[group['event_location_region'] for name, group in data.groupby(['type_of_injury',
'ammunition'])]
)
alpha = 0.05
print("Kruskal-Wallis Statistic:", result.statistic)
print("P-value:", result.pvalue)
if result.pvalue < alpha:
print("Reject the null hypothesis: There is a significant difference in
event_location_region among different combinations of type_of_injury and
ammunition.")
else:
print("Fail to reject the null hypothesis: There is no significant difference in
event_location_region among different combinations of type_of_injury and
ammunition.")
contingency_table = pd.crosstab(data['killed_by'], data['citizenship'])
chi2, p, _, _ = stats.chi2_contingency(contingency_table)
alpha = 0.05
print("Chi-Square Statistic:", chi2)
print("P-value:", p)
if p < alpha:
print("Reject the null hypothesis: There is a significant association between killed_by
and citizenship.")
else:
print("Fail to reject the null hypothesis: There is no significant association between
killed_by and citizenship.")
contingency_table = pd.crosstab(data['day_of_week_death'], data['citizenship'])
chi2, p, _, _ = stats.chi2_contingency(contingency_table)
alpha = 0.05
print("Chi-Square Statistic:", chi2)
print("P-value:", p)
if p < alpha:
print("Reject the null hypothesis: There is a significant association between
day_of_week_death and citizenship.")
else:
print("Fail to reject the null hypothesis: There is no significant association between
day_of_week_death and citizenship.")
contingency_table = pd.crosstab(data['ammunition'], data['killed_by'])
chi2, p, _, _ = stats.chi2_contingency(contingency_table)
alpha = 0.05
print("Chi-Square Statistic:", chi2)
print("P-value:", p)
if p < alpha:
print("Reject the null hypothesis: There is a significant association between
ammunition and killed_by.")
else:
print("Fail to reject the null hypothesis: There is no significant association between
ammunition and killed_by.")
"event_location_district."
"place_of_residence_district" has the highest mutual information with the target
variable, followed by "year_event" and "year_death." As a result, these features
"citizenship," "gender," "place_of_residence_district," "type_of_injury,"
"ammunition," and others were identified as important for predicting
"event_location_district." A RandomForestClassifier model was used for feature
subgroup, with all p-values being less than 0.05.
"Killed By" subgroups.
"ammunition."
"Event Location" subgroups.
"type_of_injury" and "ammunition" change, while no Simpson's Paradox is
Thus, we reject the null hypothesis, indicating a significant difference in event
"day_of_week_death" and "citizenship."
"ammunition" and "killed_by."
"ammunition" and "killed_by." It implies that the type of ammunition used is
