<<<<<<< HEAD
# Automated Web Data Collection System

## 1. Project Overview

The Automated Web Data Collection System is a Python-based project that automatically collects book information from a website, cleans the collected data, and performs basic data analysis.

The system uses web scraping techniques to extract book details from Books to Scrape and stores the collected information in CSV files.

## 2. Project Objectives

- To learn practical web scraping using Python.
- To automatically collect data from a website.
- To clean and organize collected data.
- To perform basic data analysis.
- To automate the complete data collection process.

## 3. Features

- Automatically scrapes book information from multiple pages.
- Extracts book names, prices, availability, ratings, and product URLs.
- Saves collected data into CSV files.
- Cleans collected data.
- Performs basic data analysis.
- Runs scraping, cleaning, and analysis automatically.
- Records system activities and errors using logging.

## 4. Technologies Used

- Python
- Requests
- BeautifulSoup
- CSV
- Schedule
- Subprocess
- Logging

## 5. Project Structure

```text
projects/
│
├── scraper.py
├── data_cleaning.py
├── data_analysis.py
├── automation.py
├── voice assistant.py
├── calculator.py
├── README.md
├── books.csv
├── cleaned_books.csv
├── rating_analysis.csv
└── scraper.log
```

## 6. Installation

Make sure Python is installed on your computer.

Install the required libraries:

```bash
pip install requests beautifulsoup4 schedule
```

## 7. How to Run the Project

Open the project folder in VS Code.

Run the following command in the terminal:

```bash
python automation.py
```

The automation system will:

1. Scrape book information from the website.
2. Clean the collected data.
3. Perform data analysis.
4. Save the output into CSV files.
5. Record activities and errors in scraper.log.

## 8. Output

The project generates the following files:

- `books.csv` – Stores the scraped book information.
- `cleaned_books.csv` – Stores cleaned book data.
- `rating_analysis.csv` – Stores book rating analysis.
- `scraper.log` – Records automation activities and errors.

## 9. Error Handling and Logging

The project uses Python's logging module to record important activities, successful executions, and errors.

It also uses try-except error handling to manage execution failures.

## 10. Data Source

Website: https://books.toscrape.com/

This website is designed for practicing web scraping.

## 11. Author

**Subhekshya Chapagain**

BSc CSIT Student

Python | Web Scraping | Automation
## Other Python Projects

### 1. Voice Assistant

A beginner-friendly voice assistant developed using Python. It accepts voice commands and performs basic tasks.

**Features:**
- Recognizes voice commands using speech recognition.
- Speaks responses using text-to-speech.
- Tells the current time.
- Opens YouTube.
- Opens Google.

**Technologies Used:**
- Python
- SpeechRecognition
- Pyttsx3
- Datetime
- Webbrowser

### 2. Smart Calculator

A voice-enabled calculator developed using Python. It performs basic mathematical operations and speaks the results.

**Features:**
- Addition
- Subtraction
- Multiplication
- Division
- Handles invalid number inputs.
- Prevents division by zero.
- Speaks calculation results.

**Technologies Used:**
- Python
- Pyttsx3
=======
# python-projects-
My Python projects including web scraping, automation, voice assistant, and calculator.
>>>>>>> 3e748f73b069b63fbd582d0a5308d474a99f4b2e
