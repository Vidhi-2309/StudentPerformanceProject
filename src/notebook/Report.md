# Student Performance Analysis

## Exploratory Data Analysis (EDA) Project

**Project Type:** Data Analysis / Exploratory Data Analysis\
**Tools & Libraries:** Python, Pandas, NumPy, Matplotlib, Seaborn\
**Dataset Size:** 1,000 rows × 8 columns

------------------------------------------------------------------------

## 1. Project Overview

The Student Performance Analysis project explores students' academic
scores and selected demographic and educational factors. Python
libraries are used to inspect the dataset, check data quality, calculate
descriptive statistics, create additional performance metrics, and
visualize score distributions.

The purpose of this project is to understand the structure of the data,
identify patterns in students' mathematics, reading, and writing scores,
and explore how average scores vary across groups such as gender, lunch
type, and parental education level.

## 2. Project Objectives

-   Understand the structure and characteristics of the dataset.
-   Identify categorical and numerical variables.
-   Check for missing values and duplicate records.
-   Summarize categorical variables using counts and percentages.
-   Calculate descriptive statistics for numerical variables.
-   Create total-score and average-score features.
-   Examine selected high and low reading-score observations.
-   Explore the distribution of average scores and compare groups using
    visualizations.

## 3. Tools and Technologies

  Tool / Library     Purpose
  ------------------ ----------------------------------------------------
  Python             Main programming language
  Pandas             Data loading, cleaning, manipulation, and analysis
  NumPy              Numerical computing support
  Matplotlib         Plot creation and layout
  Seaborn            Statistical data visualization
  Jupyter Notebook   Interactive analysis and documentation

## 4. Dataset Description

The dataset contains **1,000 student records and 8 columns**.

  -------------------------------------------------------------------------------
  Column                          Description             Data category
  ------------------------------- ----------------------- -----------------------
  `gender`                        Student's gender        Categorical

  `race_ethnicity`                Student's               Categorical
                                  race/ethnicity group    

  `parental_level_of_education`   Parent's education      Categorical
                                  level                   

  `lunch`                         Lunch category          Categorical

  `test_preparation_course`       Test preparation course Categorical
                                  status                  

  `math_score`                    Mathematics score       Numerical

  `reading_score`                 Reading score           Numerical

  `writing_score`                 Writing score           Numerical
  -------------------------------------------------------------------------------

The five categorical columns describe student groups and educational
circumstances. The three numerical columns contain academic scores.

## 5. Data Loading and Initial Inspection

The dataset was loaded into a Pandas DataFrame using `pd.read_csv()`.

The following methods were used for initial inspection:

-   `df.head()` displays the first five records.
-   `df.shape` returns the number of rows and columns.
-   `df.info()` provides column names, non-null counts, and data types.

The shape of the dataset is **(1000, 8)**. This means it contains 1,000
rows and 8 columns.

## 6. Data Quality Checks

### 6.1 Missing Values

The methods `df.isnull().sum()` and `df.isnull().sum().sum()` were used
to check missing values column-wise and across the entire dataset.

**Finding:** No missing (null) values were found in the dataset.

### 6.2 Duplicate Records

The method `df.duplicated().sum()` was used to count duplicate rows.

**Finding:** The dataset contains no duplicate rows.

These checks indicate that no missing-value treatment or duplicate-row
removal was required based on the checks performed.

## 7. Categorical and Numerical Columns

The columns were separated by data type using Pandas `select_dtypes()`.

-   **Categorical columns:** `gender`, `race_ethnicity`,
    `parental_level_of_education`, `lunch`, and
    `test_preparation_course`.
-   **Numerical columns:** `math_score`, `reading_score`, and
    `writing_score`.

This separation makes it easier to apply suitable analysis methods to
each type of variable.

## 8. Univariate Analysis

Univariate analysis examines one variable at a time.

### 8.1 Gender Distribution

The `value_counts()` method was used to count students in each gender
category.

  Gender        Number of students
  ----------- --------------------
  Female                       518
  Male                         482
  **Total**              **1,000**

**Finding:** Female students account for 518 records, while male
students account for 482 records. The gender distribution is relatively
balanced.

### 8.2 Categorical Frequency and Percentage

For each column, `value_counts()` was used to calculate category
frequencies. The `normalize=True` option, multiplied by 100, was used to
calculate percentages.

This analysis helps understand the distribution of categories such as
race/ethnicity, parental education, lunch type, and test preparation
status.

### 8.3 Numerical Descriptive Statistics

The `df[num_cols].describe()` method was used to generate descriptive
statistics for the three score columns.

It provides: - Count - Mean - Standard deviation - Minimum - 25th
percentile - Median (50th percentile) - 75th percentile - Maximum

These statistics summarize the central tendency, spread, and range of
students' academic scores.

## 9. Feature Engineering

Two additional columns were created from the three subject scores.

### 9.1 Total Score

The total score is the sum of mathematics, reading, and writing scores.

``` python
df['total_score'] = df[
    ['math_score', 'reading_score', 'writing_score']
].sum(axis=1)
```

### 9.2 Average Score

The average score is the mean of the three subject scores, rounded to
two decimal places.

``` python
df['average_score'] = df[
    ['math_score', 'reading_score', 'writing_score']
].mean(axis=1).round(2)
```

These features provide an overall measure of each student's performance
across the three subjects.

## 10. Reading Score Analysis

The project examined students at two points in the reading-score
distribution.

### 10.1 Students Scoring Full Marks

The condition `reading_score == 100` was used to count students who
achieved full marks in reading.

**Finding:** 17 students scored 100 marks in reading.

### 10.2 Students Scoring 20 or Below

The condition `reading_score <= 20` was used to count students with
reading scores of 20 or below.

**Finding:** 1 student scored 20 marks or below in reading.

These results describe the two selected score groups; they do not by
themselves explain why students received those scores.

## 11. Skewness Analysis

The `skew()` method was applied to the mathematics score column.

**Observed skewness:** Approximately **-0.2789**.

A negative skewness value indicates a slight left-skew in the
mathematics-score distribution. Since the value is relatively close to
zero, the distribution is approximately symmetrical, with a small
negative skew.

## 12. Data Visualization and Interpretation

Matplotlib and Seaborn were used to visualize the distribution of
average scores and compare student groups.

### 12.1 Overall Average Score Distribution

A histogram with 30 bins and a Kernel Density Estimate (KDE) curve was
created for `average_score`.

**Purpose:** To understand how students' average scores are distributed
and where scores are concentrated.

### 12.2 Average Score Distribution by Gender

A histogram using `gender` as the hue was created.

**Purpose:** To compare the average-score distributions of female and
male students.

The plot provides a visual comparison of the two groups. A visual
difference should not automatically be interpreted as evidence that
gender causes a difference in academic performance.

### 12.3 Average Score by Lunch Type

Histograms were created to compare average scores by lunch category: -
All students, grouped by lunch type. - Female students, grouped by lunch
type. - Male students, grouped by lunch type.

**Observation from the project:** Students with standard lunch tend to
have higher average scores compared with students with free/reduced
lunch.

This is an observed association in the dataset. It does not establish
that lunch type causes a change in academic performance.

### 12.4 Average Score by Parental Education Level

Histograms were created to compare average-score distributions across
parental education categories: - All students. - Female students. - Male
students.

**Purpose:** To explore how average scores are distributed across
different parental education groups and whether the patterns appear
similar across gender groups.

The plots support exploratory comparison. Specific rankings or causal
conclusions should only be reported after examining the actual group
statistics.

## 13. Key Findings

Based on the outputs and observations recorded during the analysis:

1.  The dataset contains 1,000 student records and 8 original columns.
2.  The dataset has 5 categorical columns and 3 numerical score columns.
3.  No missing values were found.
4.  No duplicate rows were found.
5.  There are 518 female students and 482 male students.
6.  Seventeen students achieved a reading score of 100.
7.  One student received a reading score of 20 or below.
8.  Mathematics scores have a skewness of approximately -0.2789,
    indicating a slight negative skew.
9.  Total score and average score features were created from
    mathematics, reading, and writing scores.
10. The visual analysis suggests that students with standard lunch tend
    to have higher average scores than students with free/reduced lunch.
11. Average-score distributions were also explored by gender and
    parental education level.

## 14. Conclusion

The Student Performance Analysis project demonstrates a complete
introductory EDA workflow using Python. The dataset was loaded and
inspected, its data quality was checked, categorical and numerical
variables were identified, and descriptive statistics were calculated.

Feature engineering was used to create total and average scores.
Reading-score conditions and mathematics-score skewness were examined.
Finally, histograms and KDE plots were used to explore average-score
distributions by gender, lunch type, and parental education level.

The analysis provides an initial understanding of the dataset and
identifies patterns that can be investigated further. The observed
relationships are descriptive and should not be treated as proof of
cause and effect.

## 15. Future Improvements

The project can be extended by:

-   Comparing mean and median scores across gender, lunch type, and
    parental education groups.
-   Creating box plots to identify score spread and possible outliers.
-   Comparing mathematics, reading, and writing scores directly.
-   Analyzing the relationship between test preparation and academic
    scores.
-   Creating a correlation heatmap for numerical variables.
-   Performing suitable statistical tests before making claims about
    group differences.
-   Building an interactive dashboard using Power BI or another
    visualization tool.

## 16. Project Structure

``` text
StudentPerformanceProject/
│
├── src/
│   ├── Data/
│   │   └── data.csv
│   │
│   ├── notebook/
│   │   ├── EDA_analysis.ipynb
│   │   └── model.ipynb
│   │
│   └── studentperformance/
│       └── __init__.py
│
├── Report.md
├── README.md
├── requirements.txt
├── pyproject.toml
└── uv.lock
```

*Note: The structure above reflects the project layout shown in the
supplied VS Code screenshot. Folder and file names can be adjusted if
the local project structure changes.*

## 17. Final Summary

This project applies Python-based exploratory data analysis to a student
performance dataset. It covers data inspection, data quality checks,
descriptive statistics, feature engineering, and visualization. It is a
useful beginner-level portfolio project demonstrating practical use of
Pandas, NumPy, Matplotlib, and Seaborn.
