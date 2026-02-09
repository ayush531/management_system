import matplotlib.pyplot as plt

def ai_generate_chart(df, chart_type="bar"):
    if df.empty:
        print("No data to visualize")
        return

    if chart_type == "bar":
        df.iloc[:, 0].value_counts().plot(kind="bar")
        plt.title("AI Generated Bar Chart")
        plt.show()

    elif chart_type == "pie":
        df.iloc[:, 0].value_counts().plot(kind="pie", autopct="%1.1f%%")
        plt.title("AI Generated Pie Chart")
        plt.show()

    elif chart_type == "line":
        df.plot(kind="line")
        plt.title("AI Generated Line Chart")
        plt.show()
