import gradio as gr
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Function to Perform EDA
def eda_analysis(file):

    # Read CSV
    df = pd.read_csv(file.name)

    # Fill missing numeric values
    for col in df.select_dtypes(include=['number']).columns:
        df[col] = df[col].fillna(df[col].mean())

    # Fill missing categorical values
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].fillna(df[col].mode()[0])

    # Summary
    summary = df.describe(include='all').to_string()

    # Missing values
    missing_values = df.isnull().sum().to_string()

    # Plot paths
    plot_paths = []

    # Histograms
    for col in df.select_dtypes(include=['number']).columns:

        plt.figure(figsize=(6,4))

        sns.histplot(df[col], bins=30, kde=True)

        plt.title(f"Distribution of {col}")

        path = f"{col}.png"

        plt.savefig(path)

        plot_paths.append(path)

        plt.close()

    # Correlation heatmap
    numeric_df = df.select_dtypes(include=['number'])

    if not numeric_df.empty:

        plt.figure(figsize=(8,5))

        sns.heatmap(
            numeric_df.corr(),
            annot=True,
            cmap="coolwarm"
        )

        plt.title("Correlation Heatmap")

        heatmap_path = "heatmap.png"

        plt.savefig(heatmap_path)

        plot_paths.append(heatmap_path)

        plt.close()

    report = f"""
DATA LOADED SUCCESSFULLY

SUMMARY:
{summary}

MISSING VALUES:
{missing_values}
"""

    return report, plot_paths


demo = gr.Interface(
    fn=eda_analysis,
    inputs=gr.File(label="Upload CSV File"),
    outputs=[
        gr.Textbox(label="EDA Report"),
        gr.Gallery(label="Visualizations")
    ],
    title="AI-Powered EDA Analyzer",
    description="Upload CSV datasets and generate automated EDA reports and visualizations."
)

demo.launch()