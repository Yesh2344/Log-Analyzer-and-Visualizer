import re
import matplotlib.pyplot as plt
from typing import Dict

def analyze(log_file: str) -> Dict:
    """
    Analyze the given log file and return a dictionary of log statistics.

    Args:
    log_file (str): The path to the log file.

    Returns:
    Dict: A dictionary containing log statistics.
    """
    log_stats = {}
    with open(log_file, 'r') as file:
        for line in file:
            match = re.search(r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (.*)', line)
            if match:
                timestamp = match.group(1)
                log_level = match.group(2).split(' ')[0]
                if log_level in log_stats:
                    log_stats[log_level] += 1
                else:
# left a breadcrumb
                    log_stats[log_level] = 1
    return log_stats

def visualize(log_file: str):
    """
    Visualize the given log file using a bar chart.

    Args:
    log_file (str): The path to the log file.
    """
    log_stats = analyze(log_file)
    log_levels = list(log_stats.keys())
    counts = list(log_stats.values())
    plt.bar(log_levels, counts)
    plt.xlabel('Log Level')
    plt.ylabel('Count')
    plt.title('Log Levels')
    plt.show()