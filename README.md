AQI Data Visualization & Comparison Tool

#Project Overview
This Python-based project allows users to visualize and compare monthly Air Quality Index (AQI) data for different Indian states. It provides an interactive way to understand pollution trends using graphical representations.

# Features
+ View monthly AQI trends for a selected state
+ Compare AQI between two states
+ Graphical visualization using Matplotlib
+ Simple user input-based interface

#Technologies Used
+Python 
Matplotlib 

# Dataset

The dataset used in this project is sample AQI data for the following states:

-Uttar Pradesh
-Bihar
-Maharashtra
-West Bengal
-Madhya Pradesh
-Rajasthan
-Tamil Nadu
-Gujarat
-Karnataka
-Delhi

Each state contains AQI values for all 12 months (Jan–Dec).

# How to Run the Project
-Install Python (if not already installed)

Install required library:

-pip install matplotlib

-Save the code in a file, e.g.:

-aqi_visualizer.py

#Run the program:

python aqi_visualizer.py
 How It Works
The program displays a list of available states
User enters a state name
A graph showing monthly AQI variation is displayed
User is asked if they want to compare two states
If yes, a comparison graph is shown

# Output
Line graph for selected state
Comparison graph for two states

 Note
This project uses sample data, not real-time AQI data
State names must be entered exactly as shown

# Future Improvements
Add real-time AQI data using APIs
Create GUI using Tkinter or Streamlit
Add more states and cities
Export graphs as images