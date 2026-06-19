# Titanic Survival Analysis 🚢

A comprehensive statistical analysis of the Titanic passenger dataset to identify patterns and factors influencing passenger survival.

## About the Project

This project analyzes data from the RMS Titanic disaster and answers key questions:
- Which demographic groups had higher survival rates?
- How did gender and age affect survival?
- What impact did passenger class have on survival chances?

## Dataset

- **Source:** Kaggle Titanic Dataset
- **Passengers:** 891
- **Features:** 12 attributes
- **File:** `data/titanic.csv`

## Key Findings

- **Overall Survival Rate:** 38.4%
- **Female Survival:** 74.2%
- **Male Survival:** 18.9%
- **First Class Survival:** 63%
- **Third Class Survival:** 24%

## Project Structure
Titanic-Survival-Analysis/

├── data/

│   └── titanic.csv                 # Raw dataset

├── src/

│   └── analysis.py                 # Main analysis script

├── results/

│   ├── survival_by_gender.png

│   ├── survival_by_class.png

│   └── age_distribution.png

├── notebooks/

│   └── titanic_analysis.ipynb      # Jupyter notebook

├── requirements.txt                 # Dependencies

├── README.md

└── .gitignore

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/smi-hdr/Titanic-Survival-Analysis.git
cd Titanic-Survival-Analysis
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Download Data
```bash
python download_data.py
```

### Run Analysis
```bash
python src/analysis.py
```

### View Results
Generated visualizations will be saved in the `results/` directory:
- `survival_by_gender.png` - Survival rates by passenger gender
- `survival_by_class.png` - Survival rates by passenger class
- `age_distribution.png` - Age distribution of passengers

## Technologies Used

- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computations
- **Matplotlib & Seaborn** - Data visualization
- **Jupyter** - Interactive notebooks
- **SciPy** - Statistical analysis

## Analysis Methods

1. **Exploratory Data Analysis (EDA)**
   - Data cleaning and handling missing values
   - Statistical summaries

2. **Visualization**
   - Bar charts for categorical comparisons
   - Histograms for distribution analysis
   - Scatter plots for relationship analysis

3. **Statistical Insights**
   - Survival rate calculations
   - Cross-tabulation analysis
   - Demographics impact assessment

## Key Insights

### Gender Impact
- Women had significantly higher survival rates (74.2%) compared to men (18.9%)
- This reflects the "Women and Children First" evacuation protocol

### Class Impact
- Passenger class was a critical factor
- First-class passengers had better access to lifeboats
- Survival rate drops significantly from first to third class

### Age Impact
- Children and young passengers had better survival chances
- Elderly passengers were less likely to survive

## Results & Conclusions

The analysis reveals that survival on the Titanic was heavily influenced by:
1. **Passenger Class** - Most significant factor
2. **Gender** - Strong correlation with survival
3. **Age** - Children had better survival rates

## Author

**GitHub:** [@smi-hdr](https://github.com/smi-hdr)

## License

This project is open source and available under the MIT License.

## References

- Dataset: https://www.kaggle.com/datasets/titanic
- Titanic History: https://en.wikipedia.org/wiki/Sinking_of_the_Titanic

---

*Last updated: June 2026*
