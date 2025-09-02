#!/usr/bin/env python3
"""
Personal Financial Analysis Tool
Analyzes CSV exports from major banks and credit cards to categorize expenses,
track income, and generate spending insights.

Supported Banks: Chase, USAA, SOFI, American Express
"""

import pandas as pd
import re
import matplotlib.pyplot as plt
import glob
import os
import sys
from pathlib import Path

# Import categorization rules
try:
    from config.categories import description_to_category
    print(f"✓ Loaded {len(description_to_category)} categorization rules")
except ImportError:
    print("⚠️  Warning: Could not import config/categories.py")
    print("   Using basic fallback categorization rules")
    # Basic fallback rules
    description_to_category = {
        'AMAZON': 'Shopping',
        'STARBUCKS': 'Food & Drink',
        'SHELL': 'Gas',
        'TARGET': 'Shopping',
        'PAYROLL': 'Income'
    }

class FinancialAnalyzer:
    """Main class for financial analysis"""
    
    def __init__(self, data_directory="."):
        self.data_directory = data_directory
        self.master_df = pd.DataFrame()
        self.excluded_keywords = [
            'Payment', 'Thank', 'TRANSFER', 'ACCT_XFER', 'Autopay', 'Zelle',
            'CREDIT CRD AUTOPAY', 'Online Transfer', 'REFUND', 'REVERSAL',
            'Transfer', 'ACH_DEBIT', 'AUTOMATIC PAYMENT', 'Synchrony Bank'
        ]
        self.income_keywords = [
            'PAYROLL', 'DIRECT DEP', 'PPD ID', 'ACH_CREDIT', 'SALARY', 
            'WAGE', 'DEPOSIT', 'INCOME', 'PAY', 'BAZAARVOICE'
        ]
    
    def categorize_transaction(self, description):
        """
        Categorizes a transaction based on keywords in its description.
        Uses flexible matching to handle spacing variations.
        """
        if not description or pd.isna(description):
            return 'Uncategorized'
            
        description = re.sub(r'\s+', ' ', str(description).upper().strip())
        
        # Sort by keyword length (longest matches first)
        sorted_keywords = sorted(description_to_category.items(), 
                               key=lambda x: len(x[0]), reverse=True)
        
        for keyword, category in sorted_keywords:
            keyword_clean = re.sub(r'\s+', ' ', keyword.upper().strip())
            if keyword_clean in description:
                return category
        
        return 'Uncategorized'
    
    def load_chase_files(self):
        """Load and process Chase CSV files"""
        chase_files = glob.glob(os.path.join(self.data_directory, 'Chase*.csv'))
        dataframes = []
        
        for file in chase_files:
            try:
                df = pd.read_csv(file, engine='python', on_bad_lines='skip')
                if df.empty:
                    continue
                
                # Handle different Chase formats
                if 'Category' in df.columns and 'Description' in df.columns and 'Amount' in df.columns:
                    # Credit card format
                    df = df[['Description', 'Category', 'Amount']].copy()
                    mask = df['Category'].isna()
                    df.loc[mask, 'Category'] = df.loc[mask, 'Description'].apply(self.categorize_transaction)
                    
                elif 'Details' in df.columns and 'Description' in df.columns:
                    # Checking account format (columns are mislabeled)
                    df = df[['Posting Date', 'Description']].copy()
                    df.columns = ['Description', 'Amount']
                    df['Category'] = df['Description'].apply(self.categorize_transaction)
                else:
                    continue
                
                df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
                df.dropna(subset=['Amount'], inplace=True)
                
                if not df.empty:
                    dataframes.append(df)
                    print(f"✓ Processed: {os.path.basename(file)} ({len(df)} transactions)")
                    
            except Exception as e:
                print(f"✗ Error processing {file}: {e}")
        
        return dataframes
    
    def load_other_bank_files(self):
        """Load USAA, SOFI, and Amex files"""
        dataframes = []
        
        # USAA files
        usaa_files = glob.glob(os.path.join(self.data_directory, '*usaa*.csv'))
        for file in usaa_files:
            try:
                df = pd.read_csv(file)
                if 'Description' in df.columns and 'Amount' in df.columns:
                    df = df[['Description', 'Amount']].copy()
                    df['Category'] = df['Description'].apply(self.categorize_transaction)
                    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
                    dataframes.append(df)
                    print(f"✓ Processed USAA: {os.path.basename(file)}")
            except Exception as e:
                print(f"✗ Error processing {file}: {e}")
        
        # SOFI files
        sofi_files = glob.glob(os.path.join(self.data_directory, 'SOFI*.csv'))
        for file in sofi_files:
            try:
                df = pd.read_csv(file)
                if 'Description' in df.columns and 'Amount' in df.columns:
                    df = df[['Description', 'Amount']].copy()
                    df['Category'] = df['Description'].apply(self.categorize_transaction)
                    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
                    dataframes.append(df)
                    print(f"✓ Processed SOFI: {os.path.basename(file)}")
            except Exception as e:
                print(f"✗ Error processing {file}: {e}")
        
        # Amex files (Excel format)
        amex_files = glob.glob(os.path.join(self.data_directory, 'Amex*.xlsx'))
        for file in amex_files:
            try:
                df = pd.read_excel(file)
                # Amex files need custom processing based on their format
                # This would need to be adapted based on actual Amex export format
                print(f"⚠️  Found Amex file: {os.path.basename(file)} (custom processing needed)")
            except Exception as e:
                print(f"✗ Error processing {file}: {e}")
        
        return dataframes
    
    def analyze_income_and_expenses(self):
        """Analyze income and expenses from the master dataframe"""
        if self.master_df.empty:
            print("No data to analyze")
            return None, None, None
        
        # Income analysis
        income_df = self.master_df[
            (self.master_df['Amount'] > 0) &
            self.master_df['Description'].str.contains(
                '|'.join(self.income_keywords), case=False, na=False
            )
        ].copy()
        
        # Expenses analysis - exclude transfers and payments
        expenses_df = self.master_df[self.master_df['Amount'] < 0].copy()
        expenses_df = expenses_df[
            ~expenses_df['Description'].str.contains(
                '|'.join(self.excluded_keywords), case=False, na=False
            )
        ]
        
        total_income = income_df['Amount'].sum()
        total_expenses = expenses_df['Amount'].sum() * -1
        
        # Category analysis
        spending_by_category = expenses_df.groupby('Category')['Amount'].sum().sort_values() * -1
        top_merchants = expenses_df.groupby('Description')['Amount'].sum().sort_values().head(10) * -1
        
        return {
            'total_income': total_income,
            'total_expenses': total_expenses,
            'net_cash_flow': total_income - total_expenses,
            'spending_by_category': spending_by_category,
            'top_merchants': top_merchants,
            'income_df': income_df,
            'expenses_df': expenses_df
        }
    
    def generate_reports(self, analysis_results):
        """Generate CSV reports and charts"""
        if not analysis_results:
            return
        
        results = analysis_results
        
        try:
            # Save CSV reports
            results['spending_by_category'].to_csv('output/spending_by_category.csv', header=['Amount'])
            results['top_merchants'].to_csv('output/top_merchants.csv', header=['Amount'])
            
            monthly_budget = results['spending_by_category'] / 12  # Assume 12 months of data
            monthly_budget.to_csv('output/monthly_budget_suggestions.csv', header=['Amount'])
            
            print("✓ CSV reports saved to output/ directory")
            
            # Generate visualization
            self.create_spending_chart(results['spending_by_category'])
            
        except Exception as e:
            print(f"✗ Error generating reports: {e}")
    
    def create_spending_chart(self, spending_data):
        """Create and save spending visualization"""
        try:
            plt.style.use('default')
            fig, ax = plt.subplots(figsize=(14, 8))
            
            bars = ax.bar(range(len(spending_data)), spending_data.values, 
                          color='steelblue', alpha=0.8)
            
            ax.set_title('Spending by Category', fontsize=16, fontweight='bold', pad=20)
            ax.set_xlabel('Category', fontsize=12)
            ax.set_ylabel('Total Spent ($)', fontsize=12)
            ax.set_xticks(range(len(spending_data)))
            ax.set_xticklabels(spending_data.index, rotation=45, ha='right')
            
            # Add value labels on bars
            for bar, value in zip(bars, spending_data.values):
                ax.text(bar.get_x() + bar.get_width()/2, 
                       bar.get_height() + max(spending_data.values)*0.01,
                       f'${value:,.0f}', ha='center', va='bottom', fontsize=10)
            
            ax.grid(axis='y', alpha=0.3)
            ax.set_axisbelow(True)
            
            plt.tight_layout()
            
            os.makedirs('output', exist_ok=True)
            plt.savefig('output/spending_by_category_chart.png', dpi=300, bbox_inches='tight')
            print("✓ Chart saved to output/spending_by_category_chart.png")
            plt.show()
            
        except Exception as e:
            print(f"✗ Error creating chart: {e}")
    
    def print_summary(self, analysis_results):
        """Print formatted analysis summary"""
        if not analysis_results:
            return
        
        results = analysis_results
        
        print("\n" + "="*60)
        print("📊 FINANCIAL ANALYSIS SUMMARY")
        print("="*60)
        print(f"💰 Total Income:     ${results['total_income']:>12,.2f}")
        print(f"💸 Total Expenses:   ${results['total_expenses']:>12,.2f}")
        print(f"📈 Net Cash Flow:    ${results['net_cash_flow']:>12,.2f}")
        
        savings_rate = (results['net_cash_flow'] / results['total_income']) * 100 if results['total_income'] > 0 else 0
        print(f"💎 Savings Rate:     {savings_rate:>12.1f}%")
        print("-" * 60)
        
        print("\n📋 SPENDING BY CATEGORY")
        print("-" * 40)
        for category, amount in results['spending_by_category'].items():
            percentage = (amount / results['total_expenses']) * 100
            print(f"{category:<25} ${amount:>8,.2f} ({percentage:4.1f}%)")
        
        print(f"\n🏪 TOP {len(results['top_merchants'])} MERCHANTS")
        print("-" * 50)
        for merchant, amount in results['top_merchants'].items():
            merchant_short = merchant[:40] + "..." if len(merchant) > 40 else merchant
            print(f"{merchant_short:<43} ${amount:>8,.2f}")
    
    def run_analysis(self):
        """Main analysis workflow"""
        print("🚀 Starting Financial Analysis")
        print("-" * 40)
        
        # Create output directory
        os.makedirs('output', exist_ok=True)
        
        # Load all data files
        all_dataframes = []
        all_dataframes.extend(self.load_chase_files())
        all_dataframes.extend(self.load_other_bank_files())
        
        if not all_dataframes:
            print("❌ No valid data files found. Please check your CSV/Excel files.")
            return
        
        # Combine all data
        self.master_df = pd.concat(all_dataframes, ignore_index=True)
        self.master_df['Description'] = self.master_df['Description'].astype(str).str.strip()
        self.master_df['Description'] = self.master_df['Description'].str.replace(r'\s+', ' ', regex=True)
        
        print(f"\n📁 Loaded {len(self.master_df)} total transactions")
        
        # Analyze data
        analysis_results = self.analyze_income_and_expenses()
        
        # Generate outputs
        self.print_summary(analysis_results)
        self.generate_reports(analysis_results)
        
        print(f"\n✅ Analysis complete! Check the output/ directory for detailed reports.")

def main():
    """Main entry point"""
    analyzer = FinancialAnalyzer()
    analyzer.run_analysis()

if __name__ == "__main__":
    main()
