# E-Commerce Data Pipeline Project

This project demonstrates a complete data pipeline for an e-commerce platform, from synthetic data generation to analysis and visualization. The pipeline includes data generation, database setup, SQL queries, and visualizations.

## Project Structure

```
ecom_project/
├── data/                    # Directory for input CSV files
│   ├── customers.csv        # Customer information
│   ├── products.csv         # Product catalog
│   ├── orders.csv           # Order records
│   ├── order_items.csv      # Order line items
│   └── payments.csv         # Payment transactions
├── outputs/                 # Generated reports and visualizations
│   ├── ecommerce_sales_report.csv    # Detailed sales report
│   ├── ecommerce_sales_report.xlsx   # Formatted Excel report
│   ├── monthly_sales_trend.png       # Sales trend visualization
│   ├── payment_methods.png           # Payment distribution
│   ├── sales_by_category.png         # Revenue by category
│   └── top_products.png              # Top performing products
├── .gitignore              # Git ignore file
├── README.md               # This file
├── ecommerce_report.sql    # SQL queries for analysis
├── generate_data.py        # Script to generate synthetic data
├── generate_visualizations.py  # Script to create visualizations
└── setup_database.py       # Script to set up SQLite database
```

## Prerequisites

- Python 3.8+
- Required Python packages (install via `pip install -r requirements.txt`):
  - pandas
  - matplotlib
  - seaborn
  - faker
  - openpyxl (for Excel export)
  - sqlite3 (included in Python standard library)

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ecom_project
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Project

### 1. Generate Synthetic Data
Run the following command to generate sample e-commerce data:
```bash
python generate_data.py
```
This will create CSV files in the `data/` directory.

### 2. Set Up the Database
Run the following command to create and populate the SQLite database:
```bash
python setup_database.py
```
This will create an `ecom.db` file with all the tables and data.

### 3. Generate Visualizations and Reports
Run the following command to create visualizations and export reports:
```bash
python generate_visualizations.py
```
This will generate visualizations in the `outputs/` directory.

### 4. Run SQL Queries
You can execute the SQL queries in `ecommerce_report.sql` using any SQLite browser or the command line:
```bash
sqlite3 ecom.db < ecommerce_report.sql
```

## Sample Queries

### 1. Sales by Category
```sql
SELECT 
    p.category,
    ROUND(SUM(oi.quantity * p.price), 2) AS total_revenue
FROM 
    order_items oi
JOIN 
    products p ON oi.product_id = p.product_id
GROUP BY 
    p.category
ORDER BY 
    total_revenue DESC;
```

### 2. Monthly Sales Trend
```sql
SELECT 
    strftime('%Y-%m', o.order_date) AS month,
    COUNT(DISTINCT o.order_id) AS order_count,
    ROUND(SUM(oi.quantity * p.price), 2) AS total_revenue
FROM 
    orders o
JOIN 
    order_items oi ON o.order_id = oi.order_id
JOIN 
    products p ON oi.product_id = p.product_id
GROUP BY 
    strftime('%Y-%m', o.order_date)
ORDER BY 
    month;
```

## Visualizations

The following visualizations are generated in the `outputs/` directory:

1. **Sales by Category**: Bar chart showing revenue by product category
2. **Monthly Sales Trend**: Line chart showing revenue and order count over time
3. **Top Products**: Horizontal bar chart of top-selling products by revenue
4. **Payment Methods**: Pie chart showing distribution of payment methods

## Output Files

- **ecommerce_sales_report.csv**: Detailed sales data in CSV format
- **ecommerce_sales_report.xlsx**: Formatted Excel version of the sales report
- ***.png**: Visualizations of key metrics

## Customization

You can modify the following files to customize the project:

- `generate_data.py`: Adjust the data generation parameters
- `ecommerce_report.sql`: Add or modify SQL queries
- `generate_visualizations.py`: Customize the visualizations

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with Python, SQLite, and popular data science libraries
- Uses Faker for generating realistic synthetic data
