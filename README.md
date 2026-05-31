# Retail Sales Data Analysis

A comprehensive **Data Analysis & Visualization** project using Python and Power BI on a retail/superstore dataset. This project focuses on data cleaning, exploratory analysis, and insightful visualizations.

## 📋 Project Overview

This project analyzes sales performance, profit trends, and customer payment behavior using two related datasets: **Orders** and **Details**.

### Objectives:
- Clean and preprocess raw sales data
- Merge multiple datasets for unified analysis
- Generate meaningful business insights
- Create interactive visualizations using Python and Power BI

## 🛠 Technologies Used

- **Python** (Pandas, Matplotlib, Seaborn)
- **Power BI** (for interactive dashboards)
- **Jupyter Notebook**
- **Excel** (cleaned dataset export)

## 📊 Dataset

- **Orders.csv**: Contains order information (Order Date, City, Customer, etc.)
- **Details.csv**: Contains transaction details (Amount, Profit, Category, Payment Mode, etc.)

## 🔧 Data Cleaning Steps

- Converted `Order Date` to proper datetime format
- Handled negative profit values (converted or removed invalid entries)
- Removed duplicate and inconsistent records
- Merged both tables on `Order ID`
- Exported cleaned data into a single Excel file with two sheets

## 📈 Key Visualizations

### 1. Payment Mode Distribution

<img width="1087" height="637" alt="Screenshot 2026-05-31 170754" src="https://github.com/user-attachments/assets/b6832c1b-8d02-480a-a5e8-a90bf46f5198" />


### 2. Profit by City

<img width="1107" height="610" alt="Screenshot 2026-05-31 170904" src="https://github.com/user-attachments/assets/0068570e-4545-44c9-8a5c-27fbc9802881" />


### 3. City & Category

<img width="1022" height="653" alt="Screenshot 2026-05-31 171515" src="https://github.com/user-attachments/assets/6e5dd091-3933-434d-9df3-fe13a9c48892" />

### 4. Profit by order date

<img width="981" height="602" alt="Screenshot 2026-05-31 171442" src="https://github.com/user-attachments/assets/037f0d3c-7d82-45e2-be07-77db604c2878" />


## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/atarek96/Data-Analysis-Project.git
cd Data-Analysis-Project
