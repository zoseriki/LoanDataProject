#This project is to create a Credit Risk Model, which estimates the probability of a default for every personal account.
#My task as a Data Analyst is to take the raw dataset and prepare it for the model the company plan to run.
#The Steps are:
#1.)

#Importing the Packages
#Setting these print options will ensure we don't often see rows of an array displayed over multiple lines.
import numpy as np
np.set_printoptions(suppress = True, linewidth = 200, precision = 2)

#Importing the Data
raw_data_np = np.genfromtxt("loan-data.csv", delimiter =  ';', encoding = 'utf-8', skip_header = 1, autostrip = True)
print(raw_data_np, "\n")

#checking for Incomplete Data
print(np.isnan(raw_data_np).sum(), '\n')

#creating a filler for all the missing entries of the dataset
temporary_fill = np.nanmax(raw_data_np)  + 1

#This holds the means for every column
temporary_mean = np.nanmean(raw_data_np, axis = 0)

print(temporary_fill, "\n")

#Extractcing the numeric minimum and maximum value for each column. So I created a variable called temporary statistics.
temp_stat = np.array([np.nanmin(raw_data_np, axis = 0),
                      temporary_mean,
                      np.nanmax(raw_data_np, axis = 0)])
print(temp_stat, '\n')
print(np.isnan(temp_stat).sum(), '\n')

#Splitting the datasets
#To split the columns
#creating a variable column_strings to get the indices of the column that contains only strings
columns_strings = np.argwhere(np.isnan(temporary_mean))
print(columns_strings)