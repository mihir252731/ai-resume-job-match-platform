from app.services.benchmarking import generate_benchmark_report


if __name__ == "__main__":
    report = generate_benchmark_report()
    print(report)
