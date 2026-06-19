# Academic Performance and CGPA Forecasting System

This project is a Python-based academic performance forecasting system designed for JNTUH-affiliated autonomous engineering students. It helps students understand their current CGPA, predict future CGPA, calculate the SGPA required to reach a target CGPA, compare future SGPA scenarios, analyze semester-wise performance trends, and estimate the impact of clearing backlogs.

## Problem Statement

Many engineering students find it difficult to understand how current CGPA, completed credits, future SGPA, target CGPA, and backlogs affect their final academic performance. This project provides a credit-weighted CGPA forecasting system to help students plan academic recovery and make better academic decisions.

## Features

- Simple future CGPA prediction
- Target CGPA planner
- Required future SGPA calculation
- Maximum possible CGPA estimation
- Future SGPA scenario comparison
- Semester-wise CGPA trend analysis
- SGPA vs CGPA visualization
- Backlog impact analyzer
- Final academic report generation

## Technologies Used

- Python
- Pandas
- Matplotlib
- Jupyter Notebook

## Formulas Used

Credit Points = SGPA × Credits

CGPA = Total Credit Points / Total Credits

Required Future SGPA =  
(Target CGPA × Total Degree Credits - Current CGPA × Completed Credits) / Remaining Credits

Maximum Possible CGPA =  
(Current Credit Points + 10 × Remaining Credits) / Total Degree Credits

## Project Workflow

1. Import required libraries
2. Load demo student academic data
3. Predict future CGPA
4. Calculate required SGPA for target CGPA
5. Compare future SGPA scenarios
6. Analyze semester-wise CGPA trend
7. Estimate backlog clearing impact
8. Generate final student report

## Outputs

The system generates:

- Semester-wise academic table
- CGPA trend graph
- SGPA vs CGPA graph
- Future SGPA scenario table
- Backlog impact table
- Final academic report

## How to Run

1. Clone or download this repository.
2. Open the Jupyter Notebook file.
3. Run all cells from top to bottom.
4. The notebook uses demo student data, so it runs automatically without manual input.

## Future Improvements

- Add Streamlit web interface
- Add user input forms
- Add CSV upload support
- Add machine learning-based CGPA prediction
- Add personalized academic recovery recommendations
- Add support for different university grading systems

## Conclusion

This project successfully forecasts CGPA using credit-weighted academic logic. It helps students understand future CGPA possibilities, target CGPA feasibility, required SGPA, semester-wise academic trends, and backlog impact. The project can be extended into a web application or machine learning-based academic performance prediction system.
