# Web Scraping Project Setup Guide

## Project Overview
This is a **complete Data Analytics Web Scraping project** designed for learning and internship submission. The project demonstrates professional web scraping techniques using Python, Beautiful Soup, and Pandas.

## Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Navigate to the project directory:**
   ```bash
   cd "Web_Scraping_Project"
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - **On Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **On macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Project

1. **Run the web scraper:**
   ```bash
   python scripts/web_scraper.py
   ```

2. **Run data analysis:**
   ```bash
   python scripts/data_analysis.py
   ```

### Project Structure

```
Web_Scraping_Project/
├── scripts/
│   ├── web_scraper.py          # Main scraping script
│   └── data_analysis.py         # Data cleaning and analysis
├── data/
│   ├── books_data.csv          # Raw scraped data (generated)
│   └── books_cleaned.csv       # Cleaned data (generated)
├── output/
│   └── (analysis outputs)
├── requirements.txt             # Python dependencies
├── README.md                    # This file
└── PROJECT_REPORT.md           # Complete project report
```

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| beautifulsoup4 | 4.12.2 | HTML parsing |
| requests | 2.31.0 | HTTP requests |
| pandas | 2.0.3 | Data manipulation |
| openpyxl | 3.1.2 | Excel support |

## Website Being Scraped

**URL:** http://books.toscrape.com/

This website is specifically designed for web scraping learning and practice. It contains:
- 1000+ books across 50 pages
- Product information: title, price, rating, availability
- Follows ethical scraping guidelines

## Code Explanation

### web_scraper.py
- **BookScraper class**: Handles all scraping operations
- **fetch_page()**: Downloads and parses HTML content
- **extract_book_data()**: Extracts structured data from HTML elements
- **scrape_books()**: Iterates through multiple pages with respectful delays
- **save_to_csv()**: Exports data to CSV format

### data_analysis.py
- **DataCleaner class**: Handles data quality and transformation
- **clean_data()**: Removes duplicates, standardizes formats
- **analyze_data()**: Generates insights and statistics
- **save_cleaned_data()**: Exports cleaned data

## Key Features

✓ **Ethical Scraping**: Respects robots.txt and includes delays between requests
✓ **Error Handling**: Comprehensive exception handling
✓ **Data Validation**: Input validation and data type checking
✓ **Clear Documentation**: Line-by-line code comments
✓ **Professional Output**: Clean CSV format with metadata

## Expected Output

- **Raw Data CSV**: 200+ books with metadata
- **Cleaned Data CSV**: Standardized format with derived features
- **Console Output**: Real-time scraping progress and statistics
- **Detailed Logs**: Information about each operation

## Ethical Considerations

This project follows best practices for web scraping:
1. ✓ Uses public, scraping-friendly website
2. ✓ Includes delays between requests (2 seconds)
3. ✓ Respects website's robots.txt
4. ✓ Minimal server load
5. ✓ Clear user-agent identification

## Troubleshooting

**Q: ModuleNotFoundError when running scripts**
A: Make sure you've installed requirements: `pip install -r requirements.txt`

**Q: Connection timeout errors**
A: Check your internet connection and ensure the website is accessible

**Q: CSV file not generated**
A: Run `web_scraper.py` first to generate raw data

## Next Steps

1. Review the complete PROJECT_REPORT.md for detailed documentation
2. Run the scraper and analyze the generated data
3. Modify the code to scrape from different websites
4. Add data visualization using matplotlib or plotly
5. Create a database instead of CSV for larger datasets

## Contact & Support

This project is designed for educational and internship purposes. For questions or modifications, refer to the inline code comments and PROJECT_REPORT.md.

---
**Created:** 2024 | **Purpose:** Data Analytics Learning & Internship Submission
