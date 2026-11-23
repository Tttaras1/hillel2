## Sales data processing engine

This project reads sales records from `data/sales.csv` one row at a time. The analytics module reads the file once and stores counts and totals by product and category. The report functions use this summary to show each metric without storing all sales records.

Run the project from this directory:

```bash
python main.py
```

The CSV file has these columns: `id`, `product`, `category`, `quantity`, `price`, and `status`.
