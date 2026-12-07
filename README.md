# Retail Analytics Project

A data analytics project focused on exploring retail transactions, understanding sales performance, analyzing customer behavior, and discovering customer segments using data science and machine learning techniques.

## Project Overview

The **Retail Analytics Project** analyzes retail transaction data to extract meaningful business insights and support data-driven decision-making.

The project combines PySpark for data processing, Python for analysis, Streamlit for interactive dashboards, and K-Means clustering for customer segmentation.

## Project Objectives

- Analyze retail sales and transaction data.
- Explore customer purchasing behavior.
- Identify sales trends and product performance.
- Evaluate promotional activities and discounts.
- Segment customers based on purchasing behavior.
- Present business insights through interactive dashboards.

## Project Structure

```text
Retail_Analytics_Project/
│
├── analysis.ipynb
├── app.py
├── bonus_clustering.ipynb
├── requirements.txt
├── README.md
├── report.pdf
│
└── dashboards/
    ├── sales.py
    ├── customer.py
    └── promotion.py
```

## Project Workflow

### 1. Data Analysis and Preprocessing

Implemented in `analysis.ipynb`.

This stage includes:

- Loading retail transaction data using PySpark.
- Exploring the dataset and understanding its structure.
- Checking missing values and data consistency.
- Processing product information.
- Extracting date-related features such as Year, Month, and Day of Week.
- Performing exploratory data analysis.
- Identifying potential outliers and unusual values.
- Generating processed CSV files for the dashboard.

**Output files:**
- `retail_data.csv`
- `products_df.csv`

These files are generated when the analysis notebook is executed.

### 2. Interactive Dashboards

Implemented using Streamlit and Plotly.

The project includes three main dashboards:

**Sales Dashboard**
- Sales performance analysis.
- Transaction trends.
- Product-related insights.

**Customer Dashboard**
- Customer purchasing behavior.
- Customer-level metrics.
- Spending and transaction analysis.

**Promotion Dashboard**
- Discount and promotion analysis.
- Promotional performance.
- Discount-related insights.

### 3. Customer Segmentation

Implemented in `bonus_clustering.ipynb`.

K-Means clustering is used to group customers based on their purchasing behavior.

The process includes:

1. Aggregating transaction data at the customer level.
2. Creating customer features:
   - Total Spending
   - Total Transactions
   - Total Items
   - Average Order Value
   - Average Items per Order
   - Discount Rate
3. Applying log transformations where appropriate.
4. Scaling features using StandardScaler.
5. Testing different K values.
6. Evaluating clustering performance using the Silhouette Score.
7. Building and analyzing the final customer clusters.
8. Visualizing customer segments using PCA and Plotly.

The results help identify different customer groups and understand their contribution to overall revenue.

## Technologies Used

- Python
- PySpark
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Matplotlib
- Jupyter Notebook
- K-Means Clustering
- PCA

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Retail-Analytics-Project.git
```

### 2. Navigate to the Project Directory

```bash
cd Retail-Analytics-Project
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare the Dataset

Download the original dataset and place it in the project directory.

**Dataset Link:** [Add Dataset URL Here]

### 5. Run the Data Analysis Notebook

Open and execute:

```text
analysis.ipynb
```

This notebook processes the original dataset and generates:

- `retail_data.csv`
- `products_df.csv`

Make sure both generated files are available in the project root directory before running the dashboard.

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Repository Files

| File | Description |
|---|---|
| `analysis.ipynb` | Data preprocessing and exploratory analysis |
| `bonus_clustering.ipynb` | Customer segmentation using K-Means |
| `app.py` | Main Streamlit application |
| `requirements.txt` | Project dependencies |
| `report.pdf` | Project report |
| `dashboards/` | Dashboard modules |

## Team Members

- **Assem Abdelgawad Mohamed**
- **Mohamed Yasser Anwer**

## Project Goal

To transform retail transaction data into meaningful business insights through data processing, visualization, and machine learning, helping businesses better understand sales performance, customer behavior, and purchasing patterns.

---

**Retail Analytics Project | Data Science & Business Intelligence**
