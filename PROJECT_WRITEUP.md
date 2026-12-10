# Python Skill Application – Project Details

## Project title
Student Performance Analysis using Python

## Problem addressed
Student marks are often stored in spreadsheets or CSV files. Reviewing every row manually makes it harder to compare subjects, calculate class averages, and identify students who may need additional support. This project automates those basic analysis tasks.

## Solution developed
The program reads a CSV dataset containing student attendance, reported study hours, and marks in Mathematics, Science, English, and Computer Science. It validates the required columns and numeric ranges, handles missing numeric entries by filling them with the relevant column average, and removes records without a student ID or name. It then calculates each student's total and average marks, checks whether the student achieved at least 35 marks in every subject, and assigns a performance band.

The program produces individual student results, a subject-wise summary, a class summary, and two charts. The charts help compare average marks across subjects and explore the relationship between reported study hours and average marks. The project uses pandas for data loading and analysis and Matplotlib for visualizations.

## Tools and concepts
Python, pandas, Matplotlib, CSV file handling, data validation, missing-value handling, aggregation, conditional logic, and data visualization.

## Dataset and limitations
The included dataset contains fictional sample records created for demonstration. It is not real student or institutional data. The pass threshold and performance bands are example rules and should be changed to match the institution's actual policy. The charts show patterns only; they do not establish that study hours cause higher marks.

## How to run
Install the packages with `pip install -r requirements.txt`, then run `python src/analysis.py`. The generated reports are saved in the `outputs` folder.

## Personal contribution statement
This project package was prepared as a portfolio starter for Sufiyan Pasha. Before submitting it as completed personal work, run it, understand the code, make at least one meaningful change, and be prepared to explain the calculations and output files.
