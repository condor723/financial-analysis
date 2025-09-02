"""
Transaction Categorization Rules

This file contains the comprehensive mapping dictionary used to automatically
categorize transactions based on keywords in their descriptions.

Rules are applied in order of keyword length (longest first) to ensure
more specific matches take precedence over general ones.

Usage:
    from config.categories import description_to_category
    category = categorize_transaction(description, description_to_category)
"""

# Comprehensive dictionary to map keywords in transaction descriptions to categories
description_to_category = {
    # ================================
    # INCOME SOURCES
    # ================================
    'BAZAARVOICE': 'Income',
    'PAYROLL': 'Income',
    'DIRECT DEP': 'Income',
    'PPD ID': 'Income',
    'ACH_CREDIT': 'Income',
    'SALARY': 'Income',
    'TAX REFUND': 'Income',
    'IRS TREAS 310': 'Income',
    
    # ================================
    # FOOD & RESTAURANTS
    # ================================
    'H-E-B': 'Groceries',
    'HEB': 'Groceries',
    'WHOLEFDS': 'Groceries',
    'WHOLE FOODS': 'Groceries',
    'COSTCO': 'Groceries',
    'TRADER JOES': 'Groceries',
    'KROGER': 'Groceries',
    'NATURAL GROCERS': 'Groceries',
    'SPROUTS': 'Groceries',
    'H MART': 'Groceries',
    'SAFEWAY': 'Groceries',
    'INSTACART': 'Groceries',
    'IC*': 'Groceries',
    
    # Restaurants & Fast Food
    'STARBUCKS': 'Food & Drink',
    'DOORDASH': 'Food & Drink',
    'DD DOORDASH': 'Food & Drink',
    'DD *DOORDASH': 'Food & Drink',
    'CHICK-FIL-A': 'Food & Drink',
    'CHIPOTLE': 'Food & Drink',
    'MCDONALD': 'Food & Drink',
    'WHATABURGER': 'Food & Drink',
    'WENDYS': 'Food & Drink',
    'RAISING CANES': 'Food & Drink',
    'SONIC DRIVE': 'Food & Drink',
    'TACO BELL': 'Food & Drink',
    'DAIRY QUEEN': 'Food & Drink',
    'SUBWAY': 'Food & Drink',
    'KFC': 'Food & Drink',
    'IHOP': 'Food & Drink',
    'OLIVE GARDEN': 'Food & Drink',
    'TEXAS ROADHOUSE': 'Food & Drink',
    'TACO CABANA': 'Food & Drink',
    'JIMMY JOHNS': 'Food & Drink',
    'KERBEY LANE': 'Food & Drink',
    'KURA': 'Food & Drink',
    'SQ *KURA': 'Food & Drink',
    'CAVA': 'Food & Drink',
    'MENCHIES': 'Food & Drink',
    'MEN341': 'Food & Drink',
    
    # Coffee & Beverages
    'COFFEE': 'Food & Drink',
    'JAMBA': 'Food & Drink',
    'SMOOTHIE KING': 'Food & Drink',
    'TROPICAL SMOOTHIE': 'Food & Drink',
    'TEAPIOCA': 'Food & Drink',
    
    # General restaurant patterns
    'SQ *': 'Food & Drink',  # Square point-of-sale
    'TST*': 'Food & Drink',  # Toast point-of-sale
    'RESTAURANT': 'Food & Drink',
    'CAFE': 'Food & Drink',
    'DINER': 'Food & Drink',
    'BISTRO': 'Food & Drink',
    'GRILL': 'Food & Drink',
    'BAKERY': 'Food & Drink',
    
    # ================================
    # TRANSPORTATION & AUTOMOTIVE
    # ================================
    
    # Gas Stations
    'SHELL': 'Gas',
    'CHEVRON': 'Gas',
    'TEXACO': 'Gas',
    'EXXON': 'Gas',
    'MOBIL': 'Gas',
    '7-ELEVEN': 'Gas',
    'CIRCLE K': 'Gas',
    'BUC-EE': 'Gas',
    'CEFCO': 'Gas',
    'COSTCO GAS': 'Gas',
    
    # Transportation Services
    'UBER': 'Transportation',
    'LYFT': 'Transportation',
    'TAXI': 'Transportation',
    'CAPMETRO': 'Transportation',
    'BYT* CMTA': 'Transportation',
    
    # Parking & Tolls
    'HCTRA': 'Transportation',
    'HCTRA EZTAG': 'Transportation',
    'EZTAGSTPPD': 'Transportation',
    'ERACTOLL': 'Transportation',
    'RMA TOLL': 'Transportation',
    'LAZ PARKING': 'Transportation',
    'PARKING': 'Transportation',
    'PREMIUM PARKING': 'Transportation',
    
    # Car Services
    'TOYOTA': 'Automotive',
    'TOYOTA OF CEDAR': 'Automotive',
    'GO CARWASH': 'Automotive',
    'OIL CHANGE': 'Automotive',
    'ENTERPRISE': 'Automotive',
    'NATIONAL CAR': 'Automotive',
    
    # ================================
    # TRAVEL
    # ================================
    'SOUTHWEST': 'Travel',
    'AMERICAN AIR': 'Travel',
    'ALASKA AIR': 'Travel',
    'UNITED': 'Travel',
    'DELTA': 'Travel',
    'AIRBNB': 'Travel',
    'EXPEDIA': 'Travel',
    'BOOKING.COM': 'Travel',
    'HOTELS.COM': 'Travel',
    'MARRIOTT': 'Travel',
    'HOLIDAY INN': 'Travel',
    'HILTON': 'Travel',
    'ULTRAPARK': 'Travel',
    'AUSTIN AIRPORT': 'Travel',
    
    # ================================
    # SHOPPING & RETAIL
    # ================================
    'AMAZON': 'Shopping',
    'AMAZON MKTPL': 'Shopping',
    'AMAZON MKTPLACE': 'Shopping',
    'AMZN': 'Shopping',
    'WALMART': 'Shopping',
    'WAL-MART': 'Shopping',
    'TARGET': 'Shopping',
    'COSTCO WHSE': 'Shopping',  # Non-grocery Costco purchases
    'BEST BUY': 'Shopping',
    'HOME DEPOT': 'Home',
    'THE HOME DEPOT': 'Home',
    'LOWES': 'Home',
    'LOWE\'S': 'Home',
    
    # Clothing & Fashion
    'KOHLS': 'Shopping',
    'MARSHALLS': 'Shopping',
    'TJ MAXX': 'Shopping',
    'NORDSTROM': 'Shopping',
    'MACY\'S': 'Shopping',
    'H&M': 'Shopping',
    'FOREVER21': 'Shopping',
    'AMERICAN EAGLE': 'Shopping',
    'AEROPOSTALE': 'Shopping',
    'URBAN OUTFITTERS': 'Shopping',
    'VICTORIA SECRET': 'Shopping',
    
    # Beauty & Personal Care
    'ULTA': 'Shopping',
    'SEPHORA': 'Shopping',
    'CVS': 'Health & Wellness',
    'CVS/PHARMACY': 'Health & Wellness',
    'WALGREENS': 'Health & Wellness',
    'SALLY BEAUTY': 'Shopping',
    
    # ================================
    # HEALTH & WELLNESS
    # ================================
    'AUSTIN CHILDRENS': 'Health & Wellness',
    'AUSTINREGCLINIC': 'Health & Wellness',
    'MISELIS PSYCHIATRY': 'Health & Wellness',
    'PIVOT PSYCHOLOGY': 'Health & Wellness',
    'SMILE DOCTORS': 'Health & Wellness',
    'WIRED ORTHODONTICS': 'Health & Wellness',
    'US ACUTE': 'Health & Wellness',
    'TEAM AMBUSH': 'Health & Wellness',
    'PLANET FIT': 'Health & Wellness',
    'FLOW YOGA': 'Health & Wellness',
    'TEXAS MUAY THAI': 'Health & Wellness',
    
    # ================================
    # ENTERTAINMENT
    # ================================
    'NETFLIX': 'Entertainment',
    'SPOTIFY': 'Entertainment',
    'YOUTUBE': 'Entertainment',
    'GOOGLE *': 'Entertainment',
    'PLAYSTATION': 'Entertainment',
    'XBOX': 'Entertainment',
    'STEAM': 'Entertainment',
    'EPIC GAMES': 'Entertainment',
    'ROBLOX': 'Entertainment',
    'CINEMARK': 'Entertainment',
    'CINEPOLIS': 'Entertainment',
    'DAVE & BUSTERS': 'Entertainment',
    'SIXFLAGS': 'Entertainment',
    'DISNEY': 'Entertainment',
    
    # ================================
    # UTILITIES & BILLS
    # ================================
    'ATT': 'Utilities',
    'AT&T': 'Utilities',
    'VERIZON': 'Utilities',
    'T-MOBILE': 'Utilities',
    'SPRINT': 'Utilities',
    'ATMOS ENERGY': 'Utilities',
    'CITY OF LEANDER': 'Utilities',
    'PEDERNALES ELEC': 'Utilities',
    'AUSTIN ENERGY': 'Utilities',
    'TIME WARNER': 'Utilities',
    'SPECTRUM': 'Utilities',
    'COMCAST': 'Utilities',
    
    # ================================
    # EDUCATION
    # ================================
    'LEANDER ISD': 'Education',
    'LEANDER INDEPENDENT': 'Education',
    'PP*LEANDER ISD': 'Education',
    'AUSTIN SCHOOL OF MUSIC': 'Education',
    'LEGENDSOFLEARNING': 'Education',
    'KL RANCH CAMP': 'Education',
    
    # ================================
    # PETS
    # ================================
    'VCA ANIMAL': 'Pets',
    'VCA ANIMAL HOSP': 'Pets',
    'TOMLINSONS FEED': 'Pets',
    'POOCHIE TRENDS': 'Pets',
    'PETCO': 'Pets',
    'PETSMART': 'Pets',
    
    # ================================
    # BUSINESS & PHOTOGRAPHY
    # ================================
    'PHOTOGRAPHY': 'Photography',
    'CAMERA': 'Photography',
    'LENS': 'Photography',
    'PHOTO': 'Photography',
    'CANON': 'Photography',
    'NIKON': 'Photography',
    'SONY CAMERA': 'Photography',
    'B&H PHOTO': 'Photography',
    'ADORAMA': 'Photography',
    
    # ================================
    # FINANCIAL MANAGEMENT
    # ================================
    
    # Transfers (NOT expenses)
    'Online Transfer': 'Transfer',
    'ACCT_XFER': 'Transfer',
    'Transfer': 'Transfer',
    'ZELLE': 'Transfer',
    'VENMO': 'Transfer',
    'CASH APP': 'Transfer',
    
    # Payments (NOT expenses)
    'CHASE': 'Payment',
    'Payment to Chase': 'Payment',
    'AUTOMATIC PAYMENT': 'Payment',
    'AUTOPAY': 'Payment',
    'SYNCHRONY BANK': 'Payment',
    'Payment Thank': 'Payment',
    'CREDIT CRD AUTOPAY': 'Payment',
    
    # Insurance
    'USAA INSURANCE': 'Insurance',
    'PROG COUNTY MUT': 'Insurance',
    'FOREMOST EPM': 'Insurance',
    'STATE FARM': 'Insurance',
    'GEICO': 'Insurance',
    'ALLSTATE': 'Insurance',
    
    # Investments
    'STASH CAPITAL': 'Investment',
    'COINBASE': 'Investment',
    'ROBINHOOD': 'Investment',
    'FIDELITY': 'Investment',
    'VANGUARD': 'Investment',
    
    # ================================
    # HOUSING
    # ================================
    'AppFolio': 'Housing',
    'STETSON PROPERTY': 'Housing',
    'RENT': 'Housing',
    'APARTMENT': 'Housing',
    'MORTGAGE': 'Housing',
    
    # ================================
    # SUBSCRIPTIONS
    # ================================
    'NETFLIX': 'Subscriptions',
    'SPOTIFY': 'Subscriptions',
    'YOUTUBE PREMIUM': 'Subscriptions',
    'GOOGLE *GOOGLE STORAGE': 'Subscriptions',
    'ICLOUD': 'Subscriptions',
    'ADOBE': 'Subscriptions',
    'MICROSOFT': 'Subscriptions',
    'LASTPASS': 'Subscriptions',
    'DROPBOX': 'Subscriptions',
    
    # ================================
    # FEES & CHARGES
    # ================================
    'ATM WITHDRAWAL': 'Fees',
    'NON-CHASE ATM': 'Fees',
    'OVERDRAFT FEE': 'Fees',
    'LATE FEE': 'Fees',
    'ANNUAL FEE': 'Fees',
    'PURCHASE INTEREST': 'Fees',
    'FOREIGN TRANSACTION': 'Fees',
    
    # ================================
    # CHARITY & DONATIONS
    # ================================
    'DONATION': 'Charity',
    'FUNDRAISER': 'Charity',
    'WIKIMEDIA': 'Charity',
    'GOODWILL': 'Charity',
    'SALVATION ARMY': 'Charity',
    
    # ================================
    # GOVERNMENT & TAXES
    # ================================
    'IRS TREAS': 'Government',
    'TX.GOV': 'Government',
    'WILLIAMSON VEHREG': 'Government',
    'CITY OF AUSTIN': 'Government',
    'RECREATION.GOV': 'Government',
    'DMV': 'Government',
    'COURT': 'Government',
    
    # ================================
    # ALCOHOL & TOBACCO
    # ================================
    'SPEC\'S': 'Alcohol',
    'TOTAL WINE': 'Alcohol',
    'LIQUOR': 'Alcohol',
    'WINE': 'Alcohol',
    'BEER': 'Alcohol',
    
    # ================================
    # CATCH-ALL PATTERNS (keep at end)
    # ================================
    
    # General transaction types
    'DEBIT_CARD': 'Uncategorized',
    'MISC_DEBIT': 'Uncategorized',
    'ACH_DEBIT': 'Uncategorized',
    'CHECK': 'Uncategorized',
    'WITHDRAWAL': 'Uncategorized',
    
    # Refunds (usually positive, but categorize for tracking)
    'REFUND': 'Refund',
    'RETURN': 'Refund',
    'REVERSAL': 'Refund',
    'CREDIT BALANCE': 'Refund',
}

# Category groupings for analysis
EXPENSE_CATEGORIES = {
    'Essential': [
        'Groceries', 'Utilities', 'Gas', 'Housing', 'Insurance',
        'Health & Wellness', 'Transportation', 'Education'
    ],
    'Lifestyle': [
        'Food & Drink', 'Shopping', 'Entertainment', 'Subscriptions',
        'Personal Care', 'Alcohol'
    ],
    'Variable': [
        'Travel', 'Automotive', 'Home', 'Pets', 'Charity'
    ],
    'Business': [
        'Photography', 'Business'
    ],
    'Financial': [
        'Transfer', 'Payment', 'Investment', 'Fees'
    ]
}

INCOME_CATEGORIES = [
    'Income', 'Photography Income', 'Investment Income', 
    'Refund', 'Government'
]
