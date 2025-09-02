#!/usr/bin/env python3
"""
Setup script for Personal Financial Analysis Tool
Creates necessary directories and checks dependencies
"""

import os
import sys
import subprocess
import pkg_resources

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✓ Python version: {sys.version.split()[0]}")
    return True

def install_requirements():
    """Install required packages"""
    requirements = [
        'pandas>=1.5.0',
        'matplotlib>=3.5.0', 
        'openpyxl>=3.0.0',
        'numpy>=1.20.0'
    ]
    
    print("📦 Checking required packages...")
    
    missing_packages = []
    for requirement in requirements:
        try:
            pkg_resources.require([requirement])
            print(f"✓ {requirement}")
        except pkg_resources.DistributionNotFound:
            missing_packages.append(requirement.split('>=')[0])
            print(f"❌ {requirement}")
        except pkg_resources.VersionConflict:
            missing_packages.append(requirement.split('>=')[0])
            print(f"⚠️  {requirement} (version conflict)")
    
    if missing_packages:
        print(f"\n📥 Installing missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([
                sys.executable, '-m', 'pip', 'install', '--upgrade'
            ] + missing_packages)
            print("✓ All packages installed successfully")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error installing packages: {e}")
            return False
    else:
        print("✅ All required packages are installed")
    
    return True

def create_directories():
    """Create necessary directories"""
    directories = [
        'config',
        'src', 
        'output',
        'data',
        'docs',
        'examples'
    ]
    
    print("📁 Creating directories...")
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ {directory}/")
    
    return True

def create_gitignore():
    """Create .gitignore file"""
    gitignore_content = """# Data files - NEVER commit personal financial data
*.csv
*.xlsx
*.xls
data/
personal_data/

# Output files
output/
*.png
*.jpg
*.pdf

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# Jupyter Notebooks
.ipynb_checkpoints

# Environment variables
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Personal configuration overrides
config_personal.py
"""
    
    with open('.gitignore', 'w') as f:
        f.write(gitignore_content)
    print("✓ Created .gitignore")

def create_example_config():
    """Create example configuration files"""
    
    # Create example data placement instructions
    data_readme = """# Data Directory

Place your exported CSV and Excel files in this directory:

## Supported File Naming Patterns:
- Chase files: `Chase*.csv`
- USAA files: `*usaa*.csv` 
- SOFI files: `SOFI*.csv`
- Amex files: `Amex*.xlsx`

## File Structure Example:
```
data/
├── Chase7770_Activity20240101_20241231.csv
├── Chase0738_Activity.csv
├── usaa_checking_2024.csv
├── SOFIChecking2024.csv
├── SOFISavings2024.csv
└── Amex_2024.xlsx
```

## ⚠️ SECURITY REMINDER:
- Never commit these files to Git
- Keep personal financial data secure
- The .gitignore file excludes these automatically
"""
    
    with open('data/README.md', 'w') as f:
        f.write(data_readme)
    print("✓ Created data/README.md")

def main():
    """Main setup process"""
    print("🚀 Setting up Personal Financial Analysis Tool")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    if not create_directories():
        sys.exit(1)
    
    # Install requirements  
    if not install_requirements():
        sys.exit(1)
    
    # Create configuration files
    create_gitignore()
    create_example_config()
    
    print("\n" + "=" * 50)
    print("✅ Setup complete!")
    print("\nNext steps:")
    print("1. Place your CSV/Excel files in the project directory")
    print("2. Run: python src/financialanalysis.py")
    print("3. Check the output/ directory for results")
    print("\n📖 See README.md for detailed usage instructions")

if __name__ == "__main__":
    main()
