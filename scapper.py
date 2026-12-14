
import requests
from bs4 import BeautifulSoup
import csv

# Website URL
url = "https://realpython.github.io/fake-jobs/"

try:
    # Send request to website
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    print("Website connected successfully!")

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all job cards
    job_cards = soup.find_all("div", class_="card-content")

    jobs = []

    # Extract job information
    for card in job_cards:

        title = card.find("h2", class_="title")
        company = card.find("h3", class_="company")
        location = card.find("p", class_="location")
        links = card.find_all("a", href=True)
        

        job_title = title.get_text(strip=True) if title else "N/A"
        company_name = company.get_text(strip=True) if company else "N/A"
        job_location = location.get_text(strip=True) if location else "N/A"

        job_url = links[1]["href"] if len(links) > 1 else "N/A"

        jobs.append({
            "Job Title": job_title,
            "Company": company_name,
            "Location": job_location,
            "Job URL": job_url
        })

    # Save job details into CSV
    with open("jobs.csv", "w", newline="", encoding="utf-8") as file:

        fieldnames = ["Job Title", "Company", "Location", "Job URL"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(jobs)

    print("Scraping completed successfully!")
    print("Total jobs scraped:", len(jobs))
    print("Data saved in jobs.csv")

except requests.exceptions.RequestException as error:
    print("Website connection error:", error)
