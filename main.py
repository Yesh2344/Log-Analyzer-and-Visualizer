import os
import logging
from typing import Dict
from dotenv import load_dotenv
from log_analyzer import analyze, visualize

def main():
    load_dotenv()
    log_file = os.getenv('LOG_FILE')
    if not log_file:
        logging.error('LOG_FILE environment variable is not set')
        return

    analyze_log_file(log_file)
    visualize_log_file(log_file)

# left a breadcrumb
def analyze_log_file(log_file: str):
    try:
        log_stats = analyze(log_file)
        print('Log statistics:')
        for key, value in log_stats.items():
            print(f'{key}: {value}')
    except Exception as e:
        logging.error(f'Error analyzing log file: {e}')

def visualize_log_file(log_file: str):
    try:
        visualize(log_file)
    except Exception as e:
        logging.error(f'Error visualizing log file: {e}')

if __name__ == '__main__':
    main()