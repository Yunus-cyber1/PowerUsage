# PowerUsage
📊 Automated Anomaly Detector for Smart Home energy data. Built with Python, Pandas, Matplotlib and NumPy.
🛡️ SmartPower Anomaly Detector
SmartPower Anomaly Detector is a Python-based analytical tool designed for real-time energy monitoring and automated anomaly detection. This project demonstrates a robust integration of Object-Oriented Programming (OOP), statistical data analysis, and professional visualization.
🚀 Key FeaturesAutomated Pipeline: Seamless flow from raw CSV ingestion to graphical report generation.Statistical Filtering: Leverages the $2\sigma$ (two standard deviations) rule to dynamically calculate anomaly thresholds.Interactive Visualization: Clear Matplotlib-based charts highlighting critical spikes in consumption.Customizable Sensitivity: Easily adjust the detection rigor (Sigma parameter) via class methods.
## 🛣️ Active Development & Roadmap

This repository represents the **stable core release** for single-household analysis. The project is currently being refactored and expanded with the following planned modules:

* [ ] **Multi-Property Street Analysis:** Refactoring code structure into a modular directory model to process datasets across multiple houses on a street simultaneously.
* [ ] **Consultancy Tariff API Integration:** Integrating a live rate API to dynamically calculate monetary costs based on hourly tariff rates.
* [ ] **Automated Reporting:** Expanding automated output generation for multi-house energy distribution reports.
🛠 Tech Stack
Python 3.x

Pandas: High-level data manipulation and cleaning.

NumPy: Fast mathematical operations and array handling.

Matplotlib: Generation of publication-quality plots.
📊 Mathematical ModelThe system identifies the alert threshold ($T$) using the formula:$$T = \mu + k \cdot \sigma$$Where:$\mu$ is the mean consumption.$\sigma$ is the standard deviation.$k$ is the sensitivity coefficient (default is 2).
💡 Try It With Your Own Data!
One of the best parts of this project is its flexibility. You can test this algorithm on any time-series data (electricity, server load, or even heart rate).

Prepare your file: Create a file named data.csv in the root directory.

Format: Ensure it has two columns: Hour and Power.

Run: Execute the script, and the PowerAnalyzer class will automatically adapt its threshold to your specific dataset.
Example data.csv:


Hour,Power
0,120
1,115
2,950  <-- This will be caught as an anomaly!
...
⚙️ Installation & Usage
Clone the repository:

Bash
git clone https://github.com/Yunus-cyber1/smartpower-detector.git
Install dependencies:

Bash
pip install pandas numpy matplotlib
Run the analysis:

Bash
python src/main.py
