# CST1510 Coursework 2 — Streamlit Application

A Streamlit web application developed for the **CST1510** module (`AbdullahM01096082/CST1510_CW2`).

## Overview

This project is an interactive web application built with Python and Streamlit for CST1510 Coursework 2. It provides a clean interface for exploring data, interacting with application features, and managing underlying records.

## Features

- **Interactive Web Interface:** Built using Streamlit components, forms, and sidebar controls.
- **Data Processing & Visualization:** Loads, filters, and displays structured data with tables and charts.
- **Persistent Storage:** Reads and updates records using local storage / SQLite database integration.
- **User Access & Validation:** Handles user inputs and session state across views.

## Installation & Setup

git clone [https://github.com/AbdullahM01096082/CST1510_CW2.git](https://github.com/AbdullahM01096082/CST1510_CW2.git)
cd CST1510_CW2

## Project Structure

```text
CST1510_CW2/
├── main.py               # Main Streamlit application entry point
├── fetch_data.py         # Data retrieval utilities
├── load_data.py          # Data loading and preprocessing scripts
├── requirements.txt      # Python package dependencies
├── pages/                # Additional Streamlit multi-page views
├── app_model/            # Application logic and data models
├── DATA/                 # Datasets and SQLite database files
├── .gitignore            # Git ignore rules
└── README.md             # Project documentation
```

## Install required dependencies:

pip install -r requirements.txt

## Usage

streamlit run main.py

## Troubleshooting
Port already in use: Start the app on another port with streamlit run app.py --server.port 8502.

ModuleNotFoundError: Ensure your virtual environment is activated and run pip install -r requirements.txt again.

File not found errors: Make sure you execute streamlit run from the root CST1510_CW2 folder so relative paths resolve properly.

## Author
Abdullah (AbdullahM01096082) — CST1510 Coursework 2

