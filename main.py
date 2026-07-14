from analyzer import analyze_data
from visualizer import create_charts

df = analyze_data("datasets/student-scores.csv")
create_charts(df)