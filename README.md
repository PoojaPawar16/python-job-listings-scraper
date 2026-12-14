# Python Job Listings Scraper

## 1. Project Overview

The **Python Job Listings Scraper** is a Python-based web scraping and data analytics project. It extracts job listing information from a website, stores the collected data in a CSV file, and performs data analysis and visualization.

The project uses Requests and BeautifulSoup for web scraping, Pandas for data analysis, and Matplotlib for creating visualizations.

The collected information includes job titles, company names, locations, and individual job listing URLs.

## 2. Project URL

This project is based on the Python Job Listings Scraper challenge from roadmap.sh.

https://roadmap.sh/projects/job-listings-scraper

## 3. Project Objectives

- Automate the collection of job listing information using web scraping.
- Extract relevant job details from a website.
- Store scraped information in CSV format.
- Analyze job listings using Pandas.
- Identify frequently appearing job titles, companies, and locations.
- Represent analysis results using charts and graphs.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Requests | Fetching webpage content |
| BeautifulSoup | Extracting information from HTML |
| Pandas | Data analysis |
| Matplotlib | Data visualization |
| CSV | Storing scraped data |
| VS Code | Development environment |

## 5. Data Source

**Website:** https://realpython.github.io/fake-jobs/

This website provides sample job listings for practicing web scraping.

## 6. Project Features

- Automated extraction of job listings.
- Collection of job titles, company names, locations, and job URLs.
- Exporting collected information into a CSV file.
- Displaying the first five records.
- Checking dataset structure and missing values.
- Identifying the top 10 job titles.
- Identifying the top 10 companies.
- Identifying the top 10 job locations.
- Generating horizontal bar charts using Matplotlib.
- Saving visualizations as PNG images.

## 7. Project Structure

```text
Python Job Listings Scraper/
│
├── scapper.py
├── analysis.py
├── visualization.py
├── jobs.csv
├── top_10_job_titles.png
├── top_10_companies.png
├── top_10_locations.png
└── README.md
```

## 8. Installation and Setup

### Step 1: Install Python

Install Python 3 on your system.

### Step 2: Install Required Libraries

Open the terminal and execute:

```bash
python -m pip install requests beautifulsoup4 pandas matplotlib
```

### Step 3: Run the Web Scraper

```bash
python scapper.py
```

This extracts job information and saves it into `jobs.csv`.

### Step 4: Perform Data Analysis

```bash
python analysis.py
```

This analyzes the collected job listings and displays:

- Total number of job listings.
- Top 10 job titles.
- Top 10 companies.
- Top 10 locations.
- Missing values.
- Number of unique companies.
- Number of unique job titles.

### Step 5: Generate Visualizations

```bash
python visualization.py
```

This generates three horizontal bar charts and saves them as PNG images.

## 9. Dataset Description

The collected dataset contains 100 job listings and four columns.

| Column | Description |
|---|---|
| Job Title | Name of the advertised position |
| Company | Company offering the job |
| Location | Location of the job |
| Job URL | Individual job listing URL |

### Dataset Analysis Results

- Total job listings: 100
- Unique companies: 99
- Unique job titles: 92
- Missing values: 0

## 10. Data Visualizations

### 1. Top 10 Job Titles

Displays the most frequently appearing job titles in the dataset.

### 2. Top 10 Companies by Job Listings

Shows the companies with the highest number of job listings.

### 3. Top 10 Job Locations

Displays the locations with the highest number of job listings.

All three visualizations are saved as PNG images.

## 11. Learning Outcomes

Through this project, I gained practical experience in:

- Python programming.
- Web scraping using Requests and BeautifulSoup.
- Extracting information from HTML elements.
- Working with CSV files.
- Data analysis using Pandas.
- Data visualization using Matplotlib.
- Understanding and interpreting data analysis results.

## 12. Future Enhancements

- Add more job listing websites as data sources.
- Extract additional job details such as job descriptions and employment types.
- Implement automated periodic data collection.
- Add interactive dashboards using Power BI or Streamlit.
- Enable job title and location-based filtering.

## 13. Conclusion

The Python Job Listings Scraper demonstrates how web scraping can be combined with data analysis and visualization to collect, process, and understand job listing information.

This project provides practical experience in Python, data extraction, data analysis, and visualization.

---

**Project Category:** Python | Web Scraping | Data Analytics

**Developed using:** Python, Requests, BeautifulSoup, Pandas, and Matplotlib.
