# Cryptocurrency Sentiment and Price Analysis

This project analyzes cryptocurrency market prices alongside social sentiment data to understand how online discussions and emotional tone may relate to price changes.  
Using cleaned datasets of both market prices and public sentiment, the software visualizes correlations, identifies trends, and helps users interactively explore how emotions in text might align with real-world crypto movements.

---

## Instructions for Build and Use

### Steps to Build or Run the Software

1. Clone or download the project repository.
2. Ensure you have Python 3.9+ installed on your system.
3. Install the required dependencies:  
   pip install pandas plotnine matplotlib lets-plot
4. Make sure the cleaned datasets are inside the `data/` folder:
   - data/prices_cleaned.csv
   - data/sentimentdataset_cleaned.csv
5. Get the environment variables from Gecko API and set them in your system if needed.
6. Run the main script:  
   python fetch_data.py, then clean_data.py, and finally analyze_data.py
7. Open the `dashboard.qmd` file in a Jupyter notebook or Quarto environment to view the interactive dashboard.

---

### Instructions for Using the Software

1. The program loads and merges the cleaned datasets automatically.
2. It applies **filters** (e.g., selecting specific date ranges or cryptocurrencies).
3. It performs **sorting** and **aggregations** (e.g., computing average sentiment per day).
4. It generates visualizations:
   - **Correlation plots** between sentiment and price.
   - **Interactive trend charts** where users can hover to explore data values.
5. Review the generated output visualizations directly in your Python environment or Jupyter notebook.

---

## Development Environment

To recreate the development environment, you need the following software and libraries:

- Python 3.9 or later
- pandas 2.0+
- plotnine 0.13+
- lets-plot 4.0+
- matplotlib 3.8+

---

## Useful Websites to Learn More

I found these websites helpful in developing this software:

- [pandas Documentation](https://pandas.pydata.org/docs/)
- [Plotnine User Guide](https://plotnine.org/)
- [Lets-Plot Python Library](https://lets-plot.org/)
- [Matplotlib Documentation](https://matplotlib.org/stable/contents.html)
- [Kaggle Cryptocurrency Datasets](https://www.kaggle.com/datasets)

---

## Future Work

The following improvements are planned for future updates:

- [ ] Add live data collection from Twitter or Reddit to track real-time sentiment.
- [ ] Implement predictive modeling using sentiment as a feature for price forecasting.
- [ ] Enhance interactivity with dropdown filters for date range and specific coins.
- [ ] Improve visualization design for mobile and web use.
- [ ] Include a dashboard interface with trend summaries and automatic report generation.

---
