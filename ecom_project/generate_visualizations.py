import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

# Set style for plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Create outputs directory if it doesn't exist
os.makedirs('outputs', exist_ok=True)

def get_db_connection():
    """Create a database connection to the SQLite database."""
    try:
        conn = sqlite3.connect('ecom.db')
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None

def plot_sales_by_category(conn):
    """Generate a bar plot of sales by product category."""
    query = """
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
    """
    
    df = pd.read_sql_query(query, conn)
    
    plt.figure(figsize=(12, 6))
    ax = sns.barplot(data=df, x='category', y='total_revenue', palette='viridis')
    plt.title('Total Revenue by Product Category', fontsize=16)
    plt.xlabel('Category', fontsize=12)
    plt.ylabel('Total Revenue ($)', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    
    # Add value labels on top of bars
    for p in ax.patches:
        ax.annotate(f'${p.get_height():.2f}', 
                   (p.get_x() + p.get_width() / 2., p.get_height()),
                   ha='center', va='center', 
                   xytext=(0, 10), 
                   textcoords='offset points')
    
    plt.tight_layout()
    plt.savefig('outputs/sales_by_category.png', dpi=300, bbox_inches='tight')
    print("Generated sales_by_category.png")


def plot_monthly_sales_trend(conn):
    """Generate a line plot of monthly sales trend."""
    query = """
    SELECT 
        strftime('%Y-%m', o.order_date) AS month,
        ROUND(SUM(oi.quantity * p.price), 2) AS total_revenue,
        COUNT(DISTINCT o.order_id) AS order_count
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
    """
    
    df = pd.read_sql_query(query, conn)
    
    # Convert month to datetime for better x-axis formatting
    df['date'] = pd.to_datetime(df['month'] + '-01')
    
    plt.figure(figsize=(14, 6))
    
    # Plot revenue
    ax1 = plt.gca()
    ax1.set_xlabel('Month', fontsize=12)
    ax1.set_ylabel('Total Revenue ($)', color='tab:blue')
    ax1.plot(df['date'], df['total_revenue'], 'b-', marker='o', label='Revenue')
    ax1.tick_params(axis='y', labelcolor='tab:blue')
    
    # Create a second y-axis for order count
    ax2 = ax1.twinx()
    ax2.set_ylabel('Number of Orders', color='tab:red')
    ax2.bar(df['date'], df['order_count'], alpha=0.3, color='tab:red', width=15, label='Orders')
    ax2.tick_params(axis='y', labelcolor='tab:red')
    
    plt.title('Monthly Sales Trend', fontsize=16)
    
    # Format x-axis to show month and year
    plt.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%b %Y'))
    plt.gca().xaxis.set_major_locator(plt.matplotlib.dates.MonthLocator(interval=1))
    plt.xticks(rotation=45)
    
    # Add legend
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    plt.tight_layout()
    plt.savefig('outputs/monthly_sales_trend.png', dpi=300, bbox_inches='tight')
    print("Generated monthly_sales_trend.png")


def plot_top_products(conn, top_n=10):
    """Generate a bar plot of top selling products by revenue."""
    query = f"""
    SELECT 
        p.product_name,
        p.category,
        SUM(oi.quantity) AS total_quantity,
        ROUND(SUM(oi.quantity * p.price), 2) AS total_revenue
    FROM 
        order_items oi
    JOIN 
        products p ON oi.product_id = p.product_id
    GROUP BY 
        p.product_id, p.product_name, p.category
    ORDER BY 
        total_revenue DESC
    LIMIT {top_n};
    """
    
    df = pd.read_sql_query(query, conn)
    
    plt.figure(figsize=(12, 8))
    
    # Create a color palette based on categories
    palette = sns.color_palette("husl", n_colors=df['category'].nunique())
    color_map = {category: palette[i] for i, category in enumerate(df['category'].unique())}
    
    # Create the bar plot
    ax = sns.barplot(data=df, x='total_revenue', y='product_name', 
                    hue='category', dodge=False, palette=color_map)
    
    plt.title(f'Top {top_n} Products by Revenue', fontsize=16)
    plt.xlabel('Total Revenue ($)', fontsize=12)
    plt.ylabel('Product Name', fontsize=12)
    
    # Add value labels on the bars
    for i, (_, row) in enumerate(df.iterrows()):
        ax.text(row['total_revenue'] + 5, i, 
                f"${row['total_revenue']:,.2f}\n({row['total_quantity']} units)",
                va='center', fontsize=9)
    
    # Adjust legend
    plt.legend(title='Category', bbox_to_anchor=(1.05, 1), loc='upper left')
    
    plt.tight_layout()
    plt.savefig('outputs/top_products.png', dpi=300, bbox_inches='tight')
    print("Generated top_products.png")


def plot_payment_methods(conn):
    """Generate a pie chart of payment method distribution."""
    query = """
    SELECT 
        payment_method,
        COUNT(*) AS transaction_count,
        ROUND(SUM(amount), 2) AS total_amount
    FROM 
        payments
    GROUP BY 
        payment_method
    ORDER BY 
        total_amount DESC;
    """
    
    df = pd.read_sql_query(query, conn)
    
    # Create a pie chart
    plt.figure(figsize=(10, 10))
    
    # Create a pie chart with percentage and actual values in the legend
    patches, texts, autotexts = plt.pie(
        df['total_amount'],
        labels=df['payment_method'],
        autopct='%1.1f%%',
        startangle=90,
        colors=sns.color_palette('pastel'),
        wedgeprops=dict(width=0.5, edgecolor='w')
    )
    
    # Add count and amount to the legend
    legend_labels = [
        f"{row['payment_method']}: {row['transaction_count']} transactions (${row['total_amount']:,.2f})" 
        for _, row in df.iterrows()
    ]
    
    plt.legend(patches, legend_labels, loc='center left', bbox_to_anchor=(1, 0.5))
    plt.title('Payment Method Distribution', fontsize=16)
    
    plt.tight_layout()
    plt.savefig('outputs/payment_methods.png', dpi=300, bbox_inches='tight')
    print("Generated payment_methods.png")


def export_final_report(conn):
    """Export the main sales report to a CSV file."""
    query = """
    SELECT 
        c.customer_id,
        c.name AS customer_name,
        c.email,
        p.product_id,
        p.product_name,
        p.category,
        o.order_id,
        o.order_date,
        oi.quantity,
        p.price AS unit_price,
        ROUND(oi.quantity * p.price, 2) AS total_amount,
        py.payment_method,
        py.payment_date
    FROM 
        orders o
    JOIN 
        customers c ON o.customer_id = c.customer_id
    JOIN 
        order_items oi ON o.order_id = oi.order_id
    JOIN 
        products p ON oi.product_id = p.product_id
    LEFT JOIN 
        payments py ON o.order_id = py.order_id
    ORDER BY 
        o.order_date DESC, c.name;
    """
    
    df = pd.read_sql_query(query, conn)
    
    # Format the output
    df['order_date'] = pd.to_datetime(df['order_date']).dt.strftime('%Y-%m-%d %H:%M:%S')
    df['payment_date'] = pd.to_datetime(df['payment_date']).dt.strftime('%Y-%m-%d %H:%M:%S')
    
    # Export to CSV
    output_file = 'outputs/ecommerce_sales_report.csv'
    df.to_csv(output_file, index=False)
    print(f"Exported sales report to {output_file}")
    
    # Also save an Excel version with formatting
    excel_file = 'outputs/ecommerce_sales_report.xlsx'
    with pd.ExcelWriter(excel_file, engine='xlsxwriter') as writer:
        df.to_excel(writer, sheet_name='Sales Report', index=False)
        
        # Get the xlsxwriter workbook and worksheet objects
        workbook = writer.book
        worksheet = writer.sheets['Sales Report']
        
        # Add a header format
        header_format = workbook.add_format({
            'bold': True,
            'text_wrap': True,
            'valign': 'top',
            'fg_color': '#4F81BD',
            'border': 1,
            'color': 'white'
        })
        
        # Write the column headers with the defined format
        for col_num, value in enumerate(df.columns.values):
            worksheet.write(0, col_num, value, header_format)
        
        # Set column widths
        for i, col in enumerate(df.columns):
            max_length = max(df[col].astype(str).apply(len).max(), len(col)) + 2
            # Cap the width at 30 characters
            max_length = min(max_length, 30)
            worksheet.set_column(i, i, max_length)
    
    print(f"Exported sales report to {excel_file}")


def main():
    # Connect to the database
    conn = get_db_connection()
    if conn is None:
        print("Failed to connect to the database. Exiting...")
        return
    
    try:
        print("Generating visualizations...")
        
        # Create visualizations
        plot_sales_by_category(conn)
        plot_monthly_sales_trend(conn)
        plot_top_products(conn, top_n=10)
        plot_payment_methods(conn)
        
        # Export the final report
        export_final_report(conn)
        
        print("\nAll visualizations and reports have been generated in the 'outputs' directory.")
        
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
