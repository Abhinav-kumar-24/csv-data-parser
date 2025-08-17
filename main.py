import csv
import os

# Input CSV file
INPUT_FILE = "products.csv"
ERROR_FILE = "report_errors.txt"
SUMMARY_FILE = "report_summary.txt"

def validate_product(row):
    errors = []
    try:
        price = float(row.get("Price", "0"))
        quantity = int(row.get("Quantity", "0"))

        if price < 0:
            errors.append("Negative price")
        if quantity < 0:
            errors.append("Negative quantity")
    except ValueError:
        errors.append("Invalid data type (Price/Quantity not numeric)")

    return errors


def process_products():
    if not os.path.exists(INPUT_FILE):
        print(f"❌ {INPUT_FILE} not found. Please provide input CSV.")
        return

    total_products = 0
    total_value = 0.0
    error_logs = []

    with open(INPUT_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total_products += 1
            errors = validate_product(row)

            if errors:
                error_logs.append(f"Row: {row} | Errors: {', '.join(errors)}")
            else:
                price = float(row["Price"])
                quantity = int(row["Quantity"])
                total_value += price * quantity

    # Write error report
    with open(ERROR_FILE, "w") as ef:
        if error_logs:
            ef.write("\n".join(error_logs))
        else:
            ef.write("No errors found ✅")

    # Write summary report
    avg_price = total_value / total_products if total_products > 0 else 0
    with open(SUMMARY_FILE, "w") as sf:
        sf.write(f"Total Products: {total_products}\n")
        sf.write(f"Total Value: {total_value:.2f}\n")
        sf.write(f"Average Price per Product: {avg_price:.2f}\n")

    print("✅ Reports generated successfully!")


if __name__ == "__main__":
    process_products()
