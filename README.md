# Personal Financial Analysis Tools

A comprehensive Python toolkit for analyzing personal finances from CSV exports of major banks and credit cards.

## Features

- **Multi-Bank Support**: Works with Chase, USAA, SOFI, and Amex CSV exports
- **Smart Categorization**: Automatically categorizes transactions using 200+ keyword rules
- **Expense vs Transfer Detection**: Distinguishes real expenses from internal transfers/payments
- **Business Tracking**: Separate personal and business expense analysis
- **Uncategorized Analysis**: Identifies patterns in uncategorized transactions for continuous improvement
- **Visual Reports**: Generates charts and CSV exports for detailed analysis

## Quick Start

1. **Export your bank/credit card data** as CSV files
2. **Place CSV files** in the same directory as the scripts
3. **Run the main analysis**:
   ```bash
   python financialanalysis.py
   ```
4. **Review uncategorized transactions**:
   ```bash
   python uncategorized_analysis.py
   ```

## File Structure

```
financial-analysis/
├── README.md
├── requirements.txt
├── config/
│   └── categories.py              # Main categorization rules
├── src/
│   ├── __init__.py
│   ├── financialanalysis.py       # Main analysis script
│   ├── uncategorized_analysis.py  # Uncategorized transaction analysis
│   └── extract_descriptions.py    # Extract unique descriptions from files
├── examples/
│   ├── sample_output.png
│   └── sample_data/
└── docs/
    ├── SUPPORTED_BANKS.md
    ├── CUSTOMIZATION.md
    └── FAQ.md
```

## Supported File Formats

### Chase Bank
- **Credit Cards**: CSV with columns: `Transaction Date`, `Post Date`, `Description`, `Category`, `Type`, `Amount`, `Memo`
- **Checking**: CSV with columns: `Details`, `Posting Date`, `Description`, `Amount`, `Type`, `Balance`

### USAA
- CSV with columns: `Date`, `Description`, `Original Description`, `Category`, `Amount`, `Status`

### SOFI
- **Checking/Savings**: CSV with columns: `Date`, `Description`, `Type`, `Amount`, `Current balance`, `Status`

### American Express
- Excel (.xlsx) files with standard Amex export format

## Key Categories

The system automatically categorizes transactions into:

- **Income**: Salary, tax refunds, interest
- **Housing**: Rent, utilities, maintenance  
- **Food & Drink**: Restaurants, groceries, delivery
- **Transportation**: Gas, parking, tolls, rideshares
- **Shopping**: Retail, online purchases, clothing
- **Health & Wellness**: Medical, pharmacy, fitness
- **Entertainment**: Subscriptions, movies, games
- **Travel**: Airlines, hotels, vacation expenses
- **Business**: Equipment, services, professional expenses

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/financial-analysis.git
   cd financial-analysis
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Place your CSV/Excel files in the root directory

4. Run the analysis:
   ```bash
   python src/financialanalysis.py
   ```

## Output Files

The analysis generates several output files:

- `spending_by_category_all_accounts.csv` - Total spending by category
- `monthly_budget_all_accounts.csv` - Suggested monthly budget
- `top_merchants_all_accounts.csv` - Top merchants by spending
- `spending_by_category_all_accounts_chart.png` - Visual spending chart
- `uncategorized_transactions_analysis.csv` - Detailed uncategorized transactions

## Customization

### Adding New Categories

Edit `config/categories.py` to add new keyword mappings:

```python
description_to_category = {
    'YOUR_BANK': 'Banking',
    'YOUR_GROCERY_STORE': 'Groceries',
    # Add more mappings...
}
```

### Modifying Expense Detection

The system automatically excludes transfers and payments. Modify the `excluded_keywords` list in `financialanalysis.py`:

```python
excluded_keywords = [
    'Payment', 'Transfer', 'Autopay',
    'YOUR_CUSTOM_TRANSFER_KEYWORD'
]
```

## Business Expense Tracking

For business owners, the system can separate business and personal expenses:

1. Add business-related keywords to the categories file
2. Use the `Photography` or `Business` categories for business expenses
3. Track business income separately from personal income

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add your improvements
4. Submit a pull request

Common contributions:
- New bank/credit card support
- Additional categorization rules
- Enhanced analysis features
- Bug fixes and improvements

## Privacy & Security

- **No data is transmitted**: All analysis happens locally
- **No account credentials needed**: Works with exported CSV files only
- **Open source**: Full transparency of all processing logic

## License

MIT License - Feel free to use and modify for personal and commercial use.

## Support

- **Issues**: Report bugs via GitHub Issues
- **Feature Requests**: Suggest improvements via GitHub Issues
- **Questions**: Check the FAQ in `/docs/FAQ.md`

## Example Output

```
=== FINANCIAL SUMMARY ===
Total Identified Income: $94,932.00
Total Expenses: $80,544.00
Net Cash Flow: $14,388.00

=== SPENDING BY CATEGORY (Total) ===
Uncategorized            $2,802.00
Housing                  $1,500.00
Food & Drink            $1,200.00
Transportation            $800.00
Shopping                  $600.00
```

---

**Note**: This tool is for personal financial analysis only. Always verify categorizations and consult with financial professionals for important decisions.