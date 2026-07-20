# Log Analyzer and Visualizer
[![Python Version](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

A powerful and flexible log analysis and visualization tool.

## Installation

1. Clone the repository: `git clone https://github.com/username/log-analyzer.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file based on `.env.example`
4. Run the application: `python main.py`

## Usage

* Analyze logs: `python main.py analyze --log-file path/to/logfile.log`
* Visualize logs: `python main.py visualize --log-file path/to/logfile.log`

## API Documentation

### Analyze Logs

* `analyze(log_file: str)`: Analyze the given log file and return a dictionary of log statistics.
* `analyze(log_file: str, output_file: str)`: Analyze the given log file and write the log statistics to the given output file.

### Visualize Logs

* `visualize(log_file: str)`: Visualize the given log file using a bar chart.
* `visualize(log_file: str, output_file: str)`: Visualize the given log file and save the chart to the given output file.

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License

MIT License

Copyright (c) 2023 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

<!-- left a breadcrumb -->
