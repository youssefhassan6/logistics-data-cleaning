# 🚚 Logistics Data Cleaning & Analytics Dashboard

An end-to-end data analytics project that simulates a real-world logistics dataset, performs comprehensive data cleaning, explores the data through exploratory data analysis (EDA), and presents key business insights in an interactive Streamlit dashboard.

---

## 📌 Project Overview

In real business environments, raw data is rarely clean. This project demonstrates a complete data preparation workflow by generating a deliberately messy logistics dataset and transforming it into reliable, analysis-ready data.

The project follows a complete analytics pipeline:

**Generate Dirty Data → Clean & Transform → Analyze → Visualize → Dashboard**

---

## 🚀 Features

* Generate a realistic logistics dataset with intentional data quality issues.
* Clean missing values, duplicates, inconsistent text, and formatting errors.
* Standardize city names and order status values.
* Convert prices to numeric values.
* Perform exploratory data analysis (EDA).
* Visualize important business metrics.
* Build an interactive Streamlit dashboard.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Jupyter Notebook
* Streamlit

---

## 📂 Project Structure

```text
logistics-data-cleaning/
│
├── data/
│   ├── raw/
│   │   └── dirty_logistics.csv
│   └── cleaned/
│       └── clean_logistics.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── src/
│   ├── generate_data.py
│   └── clean_data.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dashboard Metrics

The dashboard includes:

* Total Orders
* Total Revenue
* Average Delivery Time
* Orders by City
* Order Status Distribution
* Top Customers

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/logistics-data-cleaning-dashboard.git
```

Move into the project directory:

```bash
cd logistics-data-cleaning-dashboard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

Generate the dataset:

```bash
python src/generate_data.py
```

Clean the dataset:

```bash
python src/clean_data.py
```

Launch the dashboard:

```bash
python -m streamlit run app.py
```

---

## 📈 Sample Workflow

1. Generate a dirty logistics dataset.
2. Clean and standardize the data.
3. Perform exploratory data analysis.
4. Visualize business insights.
5. Explore results through the interactive dashboard.

---

## 🎯 Learning Outcomes

This project demonstrates practical skills in:

* Data Cleaning
* Data Wrangling
* Exploratory Data Analysis (EDA)
* Business Intelligence
* Data Visualization
* Dashboard Development
* Python for Data Analytics

---

## 📸 Dashboard Preview

Add screenshots of your Streamlit dashboard here after running the project.

Example:

```
images/dashboard.png
```

---

## 📄 License

This project is available for educational and portfolio purposes.

---

## 👨‍💻 Author

**Youssef Hassan**

