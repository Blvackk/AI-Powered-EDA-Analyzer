# 🤖 AI-Powered EDA Analyzer

An interactive web application that performs **Exploratory Data Analysis (EDA)** on CSV datasets. Built with **Python**, **Gradio**, **Pandas**, **Matplotlib**, and **Seaborn**, the application automatically generates statistical summaries and visualizations after a dataset is uploaded.

---

## 📌 Features

- 📂 Upload CSV datasets
- 📊 Automatic Exploratory Data Analysis
- 📈 Statistical summary of the dataset
- 🧹 Handles missing values automatically
- 📉 Histogram generation for numeric columns
- 🔥 Correlation Heatmap
- 🌐 Interactive Gradio web interface
- ⚡ One-click dataset analysis

---

## 🛠️ Tech Stack

- Python
- Gradio
- Pandas
- Matplotlib
- Seaborn

---

## 📂 Project Structure

```text
AI-Powered-EDA-Analyzer/
│
├── app.py
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Blvackk/AI-Powered-EDA-Analyzer.git
```

```bash
cd AI-Powered-EDA-Analyzer
```

---

### 2. Install dependencies

```bash
pip install gradio pandas matplotlib seaborn
```

or

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python app.py
```

Gradio will launch the application in your browser.

---

## 📊 How It Works

1. Upload a CSV file.
2. The dataset is loaded using Pandas.
3. Missing numeric values are replaced with the column mean.
4. Missing categorical values are replaced with the mode.
5. Statistical summary is generated using `describe()`.
6. Histograms are created for every numeric feature.
7. A correlation heatmap is generated.
8. Results are displayed through the Gradio interface.

---

## 📸 Output

The application provides:

- Dataset Summary
- Missing Value Report
- Histograms for Numeric Features
- Correlation Heatmap

---

## 💻 Example Workflow

```
Upload CSV
      │
      ▼
Read Dataset
      │
      ▼
Handle Missing Values
      │
      ▼
Generate Summary Statistics
      │
      ▼
Create Histograms
      │
      ▼
Generate Correlation Heatmap
      │
      ▼
Display Results in Gradio
```

---

## 🚀 Future Improvements

- Excel (.xlsx) support
- Interactive Plotly charts
- Outlier detection
- Feature importance analysis
- Downloadable PDF report
- AI-generated dataset insights using LLMs
- Automatic preprocessing recommendations
- Pair plots and box plots
- Data cleaning suggestions

---

## 👨‍💻 Author

**Pratik Lagishetty**

GitHub: https://github.com/Blvackk

---

## ⭐ Support

If you found this project useful, please consider giving it a **⭐ Star**.

---

## 📄 License

This project is licensed under the MIT License.
