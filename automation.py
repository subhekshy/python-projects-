
import schedule
import time
import subprocess
import sys
import logging
from datetime import datetime


# 1. Configure logging
logging.basicConfig(
    filename="scraper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Automation system started.")


# 2. Create automation function
def run_scraper():

    print("\n================================")
    print("Automated Scraping Started")
    print("Time:", datetime.now())
    print("================================")

    logging.info("Scraping process started.")

    try:

        # Run the scraper
        logging.info("Running scraper.py")

        subprocess.run(
            [sys.executable, "scraper.py"],
            check=True
        )

        logging.info("Scraping completed successfully.")

        # Run data cleaning
        logging.info("Running data_cleaning.py")

        subprocess.run(
            [sys.executable, "data_cleaning.py"],
            check=True
        )

        logging.info("Data cleaning completed successfully.")

        # Run data analysis
        logging.info("Running data_analysis.py")

        subprocess.run(
            [sys.executable, "data_analysis.py"],
            check=True
        )

        logging.info("Data analysis completed successfully.")

        print("\nAll tasks completed successfully!")

        logging.info("All automation tasks completed successfully.")

    except subprocess.CalledProcessError as error:

        print("Automation failed:", error)

        logging.error("Automation failed: %s", error)

    except Exception as error:

        print("Unexpected error:", error)

        logging.exception("Unexpected error occurred.")


# 3. Run automation once immediately
run_scraper()


# 4. Schedule automation every 1 minute
schedule.every(1).minutes.do(run_scraper)


print("\nAutomation is running!")
print("Next execution will happen after 1 minute.")


# 5. Keep automation running
try:

    while True:
        schedule.run_pending()
        time.sleep(1)

except KeyboardInterrupt:

    print("\nAutomation stopped by user.")

    logging.info("Automation stopped by user.")
