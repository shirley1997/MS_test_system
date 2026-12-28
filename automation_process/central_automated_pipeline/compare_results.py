
# this script compares the results CSV files of two sub-RQ1 experiment run 
# and show differences in a csv file
# for three experiment runs, change FILE_A and FILE_B and execute it again
# Rows are matched by their cell_id
# Some columns (timestamp, git_commit, github_run_id) are different 
# it is normal because they are different evetytime the central automated pipeline executed
# so these columns will be ignored in comparison


import csv

# input for the two files which should be compared / output files
FILE_A = "sub-RQ1_result/1410/results.csv"   # experiment result in 14.10.2026
FILE_B = "sub-RQ1_result/3010_final_dataset/results.csv"    # experiment result in 30.10
OUTPUT_FILE = "automation_process/central_automated_pipeline/results_diff.csv"

IGNORE_COLUMNS = {"timestamp", "git_commit", "github_run_id"}

# turn the csv file to a dict with mapping: cell_id -> row
def load_csv_as_dict(file_path):
    rows_by_cell_id = {}

    with open(file_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cell_id = row["cell_id"]
            rows_by_cell_id[cell_id] = row

    return rows_by_cell_id


#Compare two rows (dictionaries) and return a list of differences
# each difference is a tuple: (column_name, value_in_a, value_in_b)
def compare_rows(row_a, row_b):
    differences = []

    for column_name in row_a:
        if column_name in IGNORE_COLUMNS:
            continue
        value_a = row_a[column_name]
        value_b = row_b[column_name]

        if value_a != value_b:
            differences.append((column_name, value_a, value_b))
    return differences


def main():
    data_a = load_csv_as_dict(FILE_A)

    data_b = load_csv_as_dict(FILE_B)

    cell_ids_a = set(data_a.keys())
    cell_ids_b = set(data_b.keys())

    only_in_a = sorted(cell_ids_a - cell_ids_b)
    only_in_b = sorted(cell_ids_b - cell_ids_a)
    in_both = sorted(cell_ids_a & cell_ids_b)

    # put different rows in the output CSV
    diff_rows_to_write = []

    matching_count = 0
    differing_count = 0

    for cell_id in in_both:
        differences = compare_rows(data_a[cell_id], data_b[cell_id])

        if len(differences) == 0:
            matching_count += 1
        else:
            differing_count += 1
            for column_name, value_a, value_b in differences:
                diff_rows_to_write.append({
                    "cell_id": cell_id,
                    "column": column_name,
                    "value_in_a": value_a,
                    "value_in_b": value_b,
                })

    # Rows that only exist in one of the two files also count as differences.
    for cell_id in only_in_a:
        diff_rows_to_write.append({
            "cell_id": cell_id,
            "column": "<entire row>",
            "value_in_a": "<present>",
            "value_in_b": "<missing>",
        })

    for cell_id in only_in_b:
        diff_rows_to_write.append({
            "cell_id": cell_id,
            "column": "<entire row>",
            "value_in_a": "<missing>",
            "value_in_b": "<present>",
        })

    print("Summary:")
    print(f"Rows in file A: {len(data_a)}")
    print(f"Rows in file B: {len(data_b)}")
    print(f"Matching rows: {matching_count}")
    print(f"Differing rows: {differing_count}")
    print(f"Rows only in file A: {len(only_in_a)}")
    print(f"Rows only in file B: {len(only_in_b)}")

    # Write the difference CSV file
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        fieldnames = ["cell_id", "column", "value_in_a", "value_in_b"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(diff_rows_to_write)

    print(f"check file {OUTPUT_FILE} for differences")


if __name__ == "__main__":
    main()
