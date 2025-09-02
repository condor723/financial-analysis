# Supported Banks & File Formats

This tool supports CSV and Excel exports from major U.S. financial institutions. Below are detailed instructions for each supported bank.

## 🏦 Chase Bank

**Supported Account Types:**
- Credit Cards
- Checking Accounts
- Savings Accounts

**File Format:** CSV  
**Naming Pattern:** `Chase*.csv`

### Credit Card Export Format
```csv
Transaction Date,Post Date,Description,Category,Type,Amount,Memo
01/15/2024,01/16/2024,STARBUCKS STORE,Food & Drink,Sale,-4.95,
01/14/2024,01/15/2024,AMAZON.COM,Shopping,Sale,-29.99,
```

### Checking Account Export Format
```csv
Details,Posting Date,Description,Amount,Type,Balance
01/15/2024,STARBUCKS COFFEE,-4.95,DEBIT_CARD,1245.67
01/14/2024,DIRECT DEPOSIT,2500.00,ACH_CREDIT,1250.62
```

**How to Export:**
1. Log into Chase online banking
2. Go to account details
3. Select date range (recommend full year)
4. Download as CSV format

---

## 🏦 USAA

**Supported Account Types:**
- Checking Accounts
- Savings Accounts
- Credit Cards

**File Format:** CSV  
**Naming Pattern:** `*usaa*.csv`

### Export Format
```csv
Date,Description,Original Description,Category,Amount,Status
01/15/2024,STARBUCKS,STARBUCKS #12345,Food & Drink,-4.95,Posted
01/14/2024,Direct Deposit,PAYROLL DEPOSIT,Income,2500.00,Posted
```

**How to Export:**
1. Log into USAA banking
2. Select account
3. Go to "Export" or "Download"
4. Choose CSV format
5. Select date range

---

## 🏦 SOFI

**Supported Account Types:**
- Checking Accounts (SoFi Money)
- Savings Accounts
- Investment Accounts (basic transactions)

**File Format:** CSV  
**Naming Pattern:** `SOFI*.csv`

### Export Format
```csv
Date,Description,Type,Amount,Current balance,Status
01/15/2024,STARBUCKS STORE,Purchase,-4.95,1245.67,Posted
01/14/2024,Direct Deposit,Deposit,2500.00,1250.62,Posted
```

**How to Export:**
1. Log into SoFi app or website
2. Go to account transactions
3. Use export feature
4. Download as CSV

---

## 🏦 American Express

**Supported Account Types:**
- Credit Cards
- Charge Cards

**File Format:** Excel (.xlsx)  
**Naming Pattern:** `Amex*.xlsx`

### Export Format
Amex exports typically include:
- Date
- Description  
- Amount
- Category (if available)

**How to Export:**
1. Log into Amex online account
2. Go to Statements & Activity
3. Select "Download" 
4. Choose Excel format
5. Select date range

**⚠️ Note:** Amex Excel format may require additional processing. Check the source code for current implementation status.

---

## 🔧 Adding New Banks

To add support for a new bank:

1. **Identify the CSV/Excel format** by examining a sample export
2. **Update the loading function** in `src/financialanalysis.py`
3. **Add file pattern** to the glob search
4. **Map columns** to the standard format (Description, Amount, Category)
5. **Test with sample data**

### Standard Internal Format
All bank data is converted to this format:
```python
{
    'Description': str,  # Transaction description
    'Amount': float,     # Transaction amount (negative for expenses)
    'Category': str      # Assigned category
}
```

---

## 💡 Tips for Better Categorization

1. **Use descriptive file names** that include the account type and date range
2. **Export full years** of data for better analysis
3. **Keep original descriptions** - the tool works best with detailed merchant names
4. **Regular exports** - monthly or quarterly exports help track trends

---

## 🔍 Troubleshooting

### Common Issues:

**"No valid data files found"**
- Check file naming matches the patterns above
- Ensure files are in the correct directory
- Verify CSV files aren't corrupted

**"Error processing file"**
- Check if CSV has the expected columns
- Try opening file in Excel to verify format
- Look for special characters or encoding issues

**"Transactions not categorized properly"**
- Review `config/categories.py` for your specific merchants
- Add new keywords for stores you frequent
- Check that merchant names in your data match the keywords

### Getting Help:

1. Check the FAQ in `docs/FAQ.md`
2. Review sample outputs in `examples/`
3. Open a GitHub issue with:
   - Bank name and account type
   - Sample transaction (remove sensitive info)
   - Error message (if any)

---

## 🔒 Privacy & Security

- **No data transmission** - all processing happens locally
- **No credentials needed** - works with exported files only
- **Automatic .gitignore** - prevents accidental commits of financial data
- **Open source** - full transparency of all processing logic

Always keep your financial data secure and never commit personal information to version control.
