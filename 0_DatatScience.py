# OVERVIEW OF DATA SCIENCE AND ANALYTICS
# DATA SCIENCE => is an interdisciplinary field that uses scientific methods,processes.algoriths , and systems
# to eftract knowledge and insights from structured and unstructured data. It involves various technologies
# likedata cleaning,preparation ,analysis, and visualization to solve complex problesms it combibes
# programming,statistics,and domain expertise.

# ANALYTICS => refres to the process of analyzing data to find,insights, and patterns to inform decision
# makig. It involves tools and techniques that allows bussiness to extract meaningful insights from thier data.


# **TYPES OF ANALYTICS**
# 1.Descriptive Analytics =>What happened? (Historical Analysis)
# 2.Diagnostic Analytics => What did happen? (Data insights to find causes)
# 3.Predictive Analytics => What will happen? (Forecasting future trends)
# 4.Prescriptive Analytics => What should we Do? (Recommending actions)


# *** ANALYTICS V/S DATA WAREHOUSING AND MIS REPORTING ***
# ANALYTICS =>  docuses on deriving insights from data using statistical methods,machine learning,and 
# predictive models. It is forward-looking,offering insights to guide future decisions

# DATA WAREHOUSING => is the processof storing large volumes of structured data in a central repository
# to support reporting and analysis. It's primarily concernedd with data storage, preparation , and retrieval 
# for different use cases.

# MIS(Management Information System) Reporting ** involves generating reports based on historical
# data, often from a data warehouse, to help monitor performance and make informed decisions . It's 
# typically backward-loking,analyzing past performance.

# VAROUS TERMINOLOGIES ANALYTICS
# DATA MINING=>The process of finidng patterns and relationship in large datasets.
# MACHINE LEARNING(ML)=>A subset of AI where algorithm transform from data to make predicions or decisions.
# BIG DATA =>DATASET-> that are so large aor complex that traditionaldata processing tools are inadequate.
# DATA VISUALIZATION => The graphical representation of data to make insights easier to understand
# ETL(Extract , Transform, Load) => The process of extracting data from sources,transforming it into a suitable format,
# and loading it into a data warehouse.

#  ** How Bussiness Use the Power of Analytics**
# 1.CUSTOMER INSIGHTS => Understanding customer behavior,preferences, and sentiment through data analysis.
# 2.MARKETING OPTIMIZATION => Using anlytics to optimize marketing campaigns,targetting,and spend.
# 3.OPERAIONAL EFFICIENCY => Analyzing supply ddate to reduce costs and increase efficiency.
# 4.RISK MANAGEMENT => Identifying and Mitigating potential risk use predictive analytics.
# 5.PRODUCT DEVELOPMENT => Using data from customer feedback and usage to drive product innovation.

#    **VARIOUS ANALYTICS TOOLS AND USAGE**
# 1.EXCEL=> Basic analytics, data manipulation , and visualization.
# 2.TABLEAU / POWER BI => Advanced data visualization and business intelligence reporting tools.
# 3.R => Statistical computing and graphics, often used for data mining.
# 4.PYTHON =>General purpose language widely used in a data science  due toits extensive libraries for data analysis and machine learning.
# 5.SQL => Used for qurying relational databases and data manipulation.

# **PYTHON DATA SCIENCE PACKAGES / LIBRARIES OVERVIEW
# => Python has become a key language for data science,supported by powerful libraries.

# 1.NUMPY
# => A library for numerical computations and working will arrays.
# Example:
import numpy as np
# Create a 1-D array
arr=np.array([1,2,3,4,5])
print(arr)
# Performing basic operation.
print(arr+5)    #[6,7,8,9,10]

# 2.PANDAS 
# => Pandas is used for data manipulation and analysis, particularly with tabular data (think if it as Excel for Python).PythonFinalizationError
# Example:
# import pandas as pd
# # Create a DataFrame
# data = { "Name:"["Durgesh","Anoop","Saroj"], "Age": [28,34,29]}
# df = pd.DataFrame(data)
# print(df)
# # Filter Data 
# filtered_df = df[df["Age"]>30]
# print(filtered_df)

# 3.MATPLOTILIB
# =>A library for creating static,animated,and interactive visualizations in Python.
# Example:
import matplotlib.pyplot as plt
# # Plot a simple line chart
x = [1,2,3,4,5]
y = [2,3,5,7,11]
plt.plot(x,y)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Line Chart Example")
plt.show()

# 4.SEABORN
# =>Built on top of Matplotilib, Seaborn provides a higher-level interface for making statistical graphics.
# Example:
# import seaborn as sns
# import matplotlib.pyplot as plt
# Load an Example dataset
# tips = sns.load_dataset("tips")
# Create a scatter plot
# sns.scatterplot(data=tips,x="total_bill",y="tip")
# plt.show()

# 5.SCIPY
# =>SciPy is used for advanced mathematical and scientific computation such as lineear algebra ,optimization,
# integration, and more.
# Example:
# from scipy import stats
# Generate a normal distribution with mean 0 and std.dev.
# data  stats_norm.rvs(size=1000)

# Perform a t-test
# t_stat, p_value = stats.ttest_1samp(data,0)
# print("T-statistic: ",t_stat)
# print("P_value: ",p_value)

# 6.SCIKIT-LEARN (SKYLEARN)
# This library is used for machine learning in Python. It provides tools for data preprocessing , model training, and ecaluaiton.
# Example:
# from skylearn.linear_model import LinearRegression 
# import numpy as np
# Training data 
# x = np.array([[1],[2],[3],[4],[5]])
# y = np.array([2,4,6,8,10])
# Train the linear regression model
# model = LinearRegression()
# model.fit(X,y)
# Predict Values 
# predicted = model.predit(np.array([[6]]))
# print(predicted)   #Output: [12]

# Conclusion 
# Data Science and Analytics are transforming business by providing deep insights through data. Python
# is a key player in this field ,offering a wide range of libraries and tools to perform data analysis,
# visualization, and machine learning. From foundational packages like Numpy and Pandas to advanced tools like
# Scikit-learn.Python enables business to harness the power of data efficiently.