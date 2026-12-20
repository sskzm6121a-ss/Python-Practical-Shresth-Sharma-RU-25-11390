# Unit: 4
# Question Number: 4.2

import csv
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
JSON_FILE = os.path.join(BASE, "students_clean.json")
XML_FILE = os.path.join(BASE, "students_clean.xml")
HTML_FILE = os.path.join(BASE, "students_report.html")
THRESHOLD = 60.0

RECORDS = [
    ("S001", "Aarav Mehta", "Computer Science", 88.5, "Active"),
    ("S002", "Diya Sharma", "Electronics", 72.0, "Active"),
    ("S003", "Kabir Singh", "Mechanical", 45.5, "Probation"),
    ("S004", "Meera Nair", "Computer Science", 95.0, "Active"),
    ("S005", "Rohan Das", "Civil", 38.0, "Probation"),
    ("S006", "Sana Khan", "Electronics", 67.5, "Active"),
    ("S007", "Vikram Rao", "Mechanical", 59.0, "Active"),
    ("S008", "Isha Patel", "Computer Science", 81.0, "Active"),
    ("S009", "Tanvi Joshi", "Civil", 74.5, "Active"),
    ("S010", "Arjun Reddy", "Electronics", 52.0, "Probation"),
    ("S011", "Pooja Gupta", "Civil", 91.0, "Active"),
    ("S012", "Nikhil Bose", "Mechanical", 63.0, "Active"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
        writer.writerows(RECORDS)


def read_csv():
    rows = []
    with open(CSV_FILE, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            row["Score"] = float(row["Score"])
            rows.append(row)
    return rows


def compute_statistics(rows):
    scores = [r["Score"] for r in rows]
    overall = {
        "count": len(scores),
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
    }
    groups = defaultdict(list)
    for row in rows:
        groups[row["Branch"]].append(row["Score"])
    per_branch = {}
    for branch, values in sorted(groups.items()):
        per_branch[branch] = {
            "count": len(values),
            "mean": round(sum(values) / len(values), 2),
            "min": min(values),
            "max": max(values),
        }
    return overall, per_branch


def filter_records(rows, threshold):
    return [r for r in rows if r["Score"] >= threshold]


def export_json(rows, overall, per_branch):
    payload = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "threshold": THRESHOLD,
        "summary": overall,
        "branch_summary": per_branch,
        "students": rows,
    }
    with open(JSON_FILE, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=4)


def export_xml(rows, overall, per_branch):
    root = ET.Element("StudentReport", threshold=str(THRESHOLD))
    summary = ET.SubElement(root, "Summary")
    for key, value in overall.items():
        ET.SubElement(summary, key.capitalize()).text = str(value)
    branches = ET.SubElement(root, "Branches")
    for branch, stats in per_branch.items():
        node = ET.SubElement(branches, "Branch", name=branch)
        for key, value in stats.items():
            ET.SubElement(node, key.capitalize()).text = str(value)
    students = ET.SubElement(root, "Students")
    for row in rows:
        student = ET.SubElement(students, "Student", id=row["ID"])
        ET.SubElement(student, "Name").text = row["Name"]
        ET.SubElement(student, "Branch").text = row["Branch"]
        ET.SubElement(student, "Score").text = str(row["Score"])
        ET.SubElement(student, "Status").text = row["Status"]
    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)


def export_html(rows, overall, per_branch):
    style = """
    body { font-family: Arial, sans-serif; margin: 30px; background: #f4f6f8; color: #222; }
    h1 { color: #1f4e79; }
    table { border-collapse: collapse; width: 100%; background: #fff; margin-bottom: 30px; }
    th, td { border: 1px solid #ccd; padding: 8px 12px; text-align: left; }
    th { background: #1f4e79; color: #fff; }
    tr:nth-child(even) { background: #eef3f8; }
    .Active { color: #1a7f37; font-weight: bold; }
    .Probation { color: #b42318; font-weight: bold; }
    .cards span { display: inline-block; background: #fff; padding: 10px 18px; margin: 0 10px 10px 0;
                  border-left: 5px solid #1f4e79; box-shadow: 0 1px 3px rgba(0,0,0,.15); }
    """
    lines = ["<!DOCTYPE html>", "<html lang='en'>", "<head>", "<meta charset='utf-8'>",
             "<title>Student Report</title>", f"<style>{style}</style>", "</head>", "<body>",
             "<h1>Student Performance Report</h1>",
             f"<p>Records with score &ge; {THRESHOLD:.0f}. Generated {datetime.now():%d %b %Y %H:%M}.</p>",
             "<div class='cards'>"]
    for key, value in overall.items():
        lines.append(f"<span><b>{key.capitalize()}</b>: {value}</span>")
    lines.append("</div>")
    lines.append("<h2>Branch Summary</h2><table><tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr>")
    for branch, stats in per_branch.items():
        lines.append(f"<tr><td>{branch}</td><td>{stats['count']}</td><td>{stats['mean']}</td>"
                     f"<td>{stats['min']}</td><td>{stats['max']}</td></tr>")
    lines.append("</table><h2>Students</h2><table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>")
    for row in rows:
        lines.append(f"<tr><td>{row['ID']}</td><td>{row['Name']}</td><td>{row['Branch']}</td>"
                     f"<td>{row['Score']}</td><td class='{row['Status']}'>{row['Status']}</td></tr>")
    lines.append("</table></body></html>")
    with open(HTML_FILE, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))


def verify_exports(expected_count):
    with open(JSON_FILE, encoding="utf-8") as handle:
        json_count = len(json.load(handle)["students"])
    xml_count = len(ET.parse(XML_FILE).getroot().findall("./Students/Student"))
    with open(HTML_FILE, encoding="utf-8") as handle:
        html_count = handle.read().count("<td class='")
    print(f"Verification -> JSON: {json_count}, XML: {xml_count}, HTML: {html_count}, expected: {expected_count}")
    return json_count == xml_count == html_count == expected_count


def print_stats(overall, per_branch):
    print("\nOverall statistics")
    print("  " + ", ".join(f"{k}={v}" for k, v in overall.items()))
    print("\nBranch-wise statistics")
    print(f"  {'Branch':<20}{'Count':>6}{'Mean':>9}{'Min':>7}{'Max':>7}")
    for branch, stats in per_branch.items():
        print(f"  {branch:<20}{stats['count']:>6}{stats['mean']:>9.2f}{stats['min']:>7.1f}{stats['max']:>7.1f}")


def main():
    create_csv()
    rows = read_csv()
    print(f"Read {len(rows)} records from {os.path.basename(CSV_FILE)}")
    overall, per_branch = compute_statistics(rows)
    print_stats(overall, per_branch)

    selected = filter_records(rows, THRESHOLD)
    print(f"\nRecords with score >= {THRESHOLD:.0f}: {len(selected)} of {len(rows)}")
    for row in selected:
        print(f"  {row['ID']}  {row['Name']:<14}{row['Branch']:<18}{row['Score']:>6.1f}  {row['Status']}")

    sel_overall, sel_branch = compute_statistics(selected)
    export_json(selected, sel_overall, sel_branch)
    export_xml(selected, sel_overall, sel_branch)
    export_html(selected, sel_overall, sel_branch)
    print("\nExported: students_clean.json, students_clean.xml, students_report.html")
    print("All exports consistent:", verify_exports(len(selected)))


if __name__ == "__main__":
    main()
