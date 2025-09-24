# Project Overview

## A basic analysis of the CORD-19 research dataset and creating a simple Streamlit application to display the findings.

## Task Objectives
- Practice loading and exploring a real-world dataset
- Learn basic data cleaning techniques
- Create meaningful visualizations
- Build a simple interactive web application
- Present data insights effectively

## Dataset
The dataset contains information about COVID-19 research papers. The file includes:
* Paper titles and abstracts
* Publication dates
* Authors and journals
* Source information

The dataset was obtained from Kaggle:
https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge

## Tools 
The following toolkit was utilized:
- Python 3.7+
- pandas (data manipulation)
- matplotlib/seaborn (visualization)
- Streamlit (web application)
- Jupyter Notebook (optional, for exploration)
- Upload the workings on a GitHub repo

## Required packages
Install the required packages:
- open bash
- type the following command:
    **pip install pandas matplotlib seaborn streamlit**

## Step
### Part 1: Data Loading and Basic Exploration (2-3 hours)

### 1.1 Download and load the data
* Download only the metadata.csv file from the CORD-19 dataset
* Load it into a pandas DataFrame
* Examine the first few rows and data structure
### 1.2 Basic data exploration
* Check the DataFrame dimensions (rows, columns)
* Identify data types of each column
* Check for missing values in important columns
* Generate basic statistics for numerical columns

### Part 2: Data Cleaning and Preparation (2-3 hours)

### 2.1 Handle missing data
* Identify columns with many missing values
* Decide how to handle missing values (removal or filling)
* Create a cleaned version of the dataset

### 2.2 Prepare data for analysis
* Convert date columns to datetime format
* Extract year from publication date for time-based analysis
* Create new columns if needed (e.g., abstract word count)

### Part 3: Data Analysis and Visualization (3-4 hours)

### 3.1 Perform basic analysis
* Count papers by publication year
* Identify top journals publishing COVID-19 research
* Find most frequent words in titles (using simple word frequency)

### 3.2 Create visualizations
* Plot number of publications over time
* Create a bar chart of top publishing journals
* Generate a word cloud of paper titles
* Plot distribution of paper counts by source

### Part 4: Streamlit Application 
### 4.1 Build a simple Streamlit app
* Create a basic layout with title and description
* Add interactive widgets (sliders, dropdowns)
* Display your visualizations in the app
* Show a sample of the data