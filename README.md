# Python for Data Analysis PDF Scraper

A web scraper to fetch and convert "Python for Data Analysis" by Wes McKinney from [wesmckinney.com/book/](https://wesmckinney.com/book/) into a single PDF for personal use.

**Note:** For educational purposes only. Do not redistribute. Comply with copyright laws.

## Requirements

- Python 3.x
- Libraries (in `requirements.txt`):
  - beautifulsoup4==4.14.3
  - pypdf==6.6.0
  - requests==2.32.5
  - weasyprint==67.0

Install WeasyPrint dependencies per [docs](https://weasyprint.readthedocs.io/en/stable/installation.html).

## Installation

1. Clone repo:
```bash
git clone https://github.com/yourusername/python-for-data-analysis-scraper.git
cd python-for-data-analysis-scraper
```

2. Virtual env:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

 3. Install deps:
```bash
pip install -r requirements.txt
```

## Usage

Run:
```bash
python main.py
```
- The script will create a pythonForDataAnalysis/chapters directory in the current working directory.
- After all chapters are processed, it merges them into pythonForDataAnalysis.pdf in the parent directory.
- logs are written to logFile.txt for reference.

## Disclaimer

This tool is for personal, non-commercial use only. The content scraped is from a free online resource provided by the author, but generating and storing PDFs should align with fair use principles. Do not distribute the output PDF or use this script to violate copyrights. If the website structure changes, the script may break—it's not maintained for production use.

If you have questions or improvements, feel free to contribute!
