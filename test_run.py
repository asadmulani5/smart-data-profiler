import sys
import os

# Make sure Python can find your src folder
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

# Import your SmartProfiler class
from smart_data_profiler.profiler import SmartProfiler

# Initialize the profiler with your sample dataset
profiler = SmartProfiler("sample.csv")

# Run the analysis
profiler.analyze()

# Generate  HTML report
profiler.generate_html("report.html")
