from App import PVMAnalyzer
import os

if __name__ == "__main__":
    # Dynamically resolve absolute path to Data/fruit_sales.csv
    base_dir = os.path.dirname(os.path.abspath(__file__))  # Scripts/
    data_path = os.path.join(base_dir, "..", "Data", "fruit_sales.csv")

    analyzer = PVMAnalyzer(data_path=data_path)
    analyzer.load_data()
    analyzer.compute_metrics()
    analyzer.create_figure()
    analyzer.setup_dash()
    analyzer.run()
