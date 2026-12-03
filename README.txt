PROJECT NAME
============
iPhone Sales Analysis


PROJECT DESCRIPTION
===================
This project is a complete beginner-friendly Data Science mini-project that analyzes
iPhone sales. It cleans sales data, explores sales patterns, creates charts, explains
important findings, and provides an interactive Streamlit dashboard.

This project uses simulated (synthetic) data, not real company or Apple sales statistics.
The generated records are clearly labeled and reproducible using a fixed random seed.


PROJECT OBJECTIVES
==================
- Identify models with the highest revenue and units sold.
- Compare sales across regions and cities.
- Examine monthly and yearly sales trends.
- Study the relationship between price and units sold.
- Identify popular storage variants and colors.
- Understand the customer age and gender fields when available.
- Provide business insights and practical recommendations.


FEATURES
========
- Reproducible CSV dataset generator.
- Data loading and cleaning functions.
- Revenue calculation as Price multiplied by Units_Sold.
- Product, regional, time, customer, and correlation analysis.
- Static Matplotlib and Seaborn charts.
- Interactive Plotly charts in a Streamlit dashboard.
- A Jupyter notebook for exploratory analysis.
- Automated pytest tests.
- A text analysis report and beginner setup instructions.


TECHNOLOGY USED
===============
- Python: Main programming language.
- Pandas: Loading, cleaning, and analyzing tabular data.
- NumPy: Reproducible random data generation.
- Matplotlib: Saving static charts.
- Seaborn: Statistical and distribution charts.
- Plotly: Interactive dashboard charts.
- Streamlit: Browser-based dashboard.
- Jupyter Notebook: Interactive exploratory analysis.
- Scikit-learn: Included for future predictive analysis; this project does not require it.
- pytest: Automated testing.


PROJECT FOLDER STRUCTURE
========================
iPhone-Sales-Prediction/
|-- data/
|   |-- iphone_sales.csv
|   `-- iphone_sales_cleaned.csv
|-- notebooks/
|   `-- iphone_sales_analysis.ipynb
|-- src/
|   |-- __init__.py
|   |-- data_cleaning.py
|   |-- exploratory_analysis.py
|   |-- visualizations.py
|   `-- generate_dataset.py
|-- dashboard/
|   `-- app.py
|-- outputs/
|   |-- charts/
|   `-- reports/
|-- tests/
|   `-- test_analysis.py
|-- requirements.txt
|-- README.txt
|-- .gitignore
`-- main.py


DATASET DESCRIPTION
===================
The data file is at data/iphone_sales.csv. It contains 1,500 simulated records.

Column              Description
Order_ID            Unique identifier for an order.
Order_Date          Date of the simulated transaction.
iPhone_Model        iPhone model sold.
Storage_Variant     Storage capacity selected.
Color               iPhone color.
Price               Selling price of one iPhone unit.
Units_Sold          Number of units in the order.
Revenue             Price multiplied by Units_Sold.
Region              Sales region.
City                City inside the region.
Customer_Age        Simulated customer age.
Customer_Gender     Simulated customer gender category.


DATA SOURCE DISCLAIMER
=====================
No real iPhone sales were downloaded or used. The CSV is synthetic because a real public
dataset was not integrated. It is generated deterministically with NumPy random seed 42.
Do not present the results as actual Apple sales figures.


INSTALLATION REQUIREMENTS
=========================
You need:
- Windows 10 or Windows 11.
- Python 3.11 or newer.
- VS Code.
- Internet access for installing Python libraries.


HOW TO INSTALL PYTHON
=====================
1. Download Python from https://www.python.org/downloads/.
2. During installation, select "Add python.exe to PATH".
3. Open a new PowerShell window.
4. Check the installation:

   python --version

The command should print a Python version.


HOW TO OPEN THE PROJECT IN VS CODE
==================================
1. Open VS Code.
2. Choose File, then Open Folder.
3. Select the iPhone-Sales-Prediction folder.
4. Open a terminal with Terminal, then New Terminal.


HOW TO CREATE A VIRTUAL ENVIRONMENT
===================================
In PowerShell, run this from the project folder:

   python -m venv venv

A virtual environment is an isolated Python installation for this project.


HOW TO ACTIVATE THE VIRTUAL ENVIRONMENT
========================================
Run:

   venv\Scripts\Activate.ps1

PowerShell may block script execution. If so, allow activation for the current PowerShell:

   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   venv\Scripts\Activate.ps1

The terminal prompt should now begin with (venv).


HOW TO INSTALL LIBRARIES
========================
With the virtual environment activated, run:

   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt

The second command installs all libraries needed for this project.


HOW TO GENERATE THE DATA
========================
The dataset can be generated at any time with:

   python src/generate_dataset.py

The command creates data/iphone_sales.csv using fixed random seed 42.


HOW TO RUN main.py
==================
Run:

   python main.py

This loads and cleans the dataset, prints the EDA findings, creates static charts,
and writes outputs/reports/analysis_report.txt. It also generates the dataset
automatically if the CSV does not exist.


HOW TO OPEN JUPYTER NOTEBOOK
============================
Run:

   jupyter notebook

Your browser should open a Jupyter file page. Open notebooks/iphone_sales_analysis.ipynb,
then choose Kernel, Restart & Run All. To stop Jupyter, press Ctrl+C in the terminal.


HOW TO RUN THE STREAMLIT DASHBOARD
==================================
Run:

   streamlit run dashboard/app.py

Streamlit will print a local URL, normally http://localhost:8501. Open that URL in
your browser. Use the sidebar filters to update the charts and KPIs. To analyze a
different dataset, select "Upload CSV" and provide a sales CSV with Order_ID,
Order_Date, iPhone_Model, Storage_Variant, Color, Price, Units_Sold, Region, and
Customer_Age columns. Revenue is calculated from Price and Units_Sold. Select
"Project dataset" to return to the bundled data, and use "Refresh project dataset"
to reload it after changing the CSV file. To stop Streamlit, return to the terminal
and press Ctrl+C.


HOW TO RUN THE TESTS
====================
Run:

   python -m pytest tests/

A successful test run ends with "x passed".


EXPECTED OUTPUTS
================
- data/iphone_sales.csv: original simulated data.
- data/iphone_sales_cleaned.csv: cleaned data.
- outputs/charts/: PNG visualization files.
- outputs/reports/analysis_report.txt: text report with key findings.
- Jupyter notebook: beginner-friendly executed analysis.
- Streamlit dashboard: interactive browser interface.


COMMON ERRORS AND SOLUTIONS
============================

"python is not recognized"
Reinstall Python and select "Add python.exe to PATH", or open a new terminal.

"ModuleNotFoundError"
Activate the virtual environment and install requirements:
venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

"Dataset file not found"
From the project root run:
python src/generate_dataset.py
Do not move or rename the data folder.

"Cannot activate virtual environment"
Allow script execution for the current terminal:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
venv\Scripts\Activate.ps1

"streamlit is not recognized"
Activate venv, then reinstall:
python -m pip install streamlit

"No module named src"
Run project commands from the project root folder. The src folder must contain __init__.py.

"Port already in use"
Run Streamlit on another port:
streamlit run dashboard/app.py --server.port 8502


PROJECT CONCLUSION
==================
This project demonstrates a complete beginner workflow: simulated data creation,
data cleaning, exploratory analysis, visualization, reporting, dashboard creation,
testing, and documentation.


FUTURE IMPROVEMENTS
===================
- Replace simulated data with a legitimate, documented public dataset.
- Add train/test forecasting or sales prediction if more data becomes available.
- Add geographic sales maps.
- Add export buttons to the dashboard.
- Schedule monthly data refreshes.
- Add automated GitHub Actions tests.
