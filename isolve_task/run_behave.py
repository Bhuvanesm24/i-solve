import sys
from behave.__main__ import main as behave_main

if __name__ == "__main__":
    tag = "@login"
    if len(sys.argv) > 1:
        tag = sys.argv[1]
    sys.exit(
        behave_main([
            "features",
            "--tags", tag,
            "-f", "pretty"
        ])
    )

#
# import sys
# import os
# import json
# from behave.__main__ import main as behave_main
# from openpyxl import Workbook
#
#
# def generate_excel_report(json_path, excel_path):
#     if not os.path.exists(json_path):
#         print(f"JSON report not found: {json_path}")
#         return
#
#     with open(json_path, "r", encoding="utf-8") as f:
#         content = f.read().strip()
#
#     if not content:
#         print("JSON report is empty, cannot generate Excel.")
#         return
#
#     data = json.loads(content)
#
#     wb = Workbook()
#     ws = wb.active
#     ws.title = "Login Report"
#
#     # Header
#     ws.append(["Feature Name", "Status", "Duration (seconds)"])
#
#     for feature in data:
#         feature_name = feature.get("name", "Unknown Feature")
#         feature_status = feature.get("status", "unknown")
#         elements = feature.get("elements", [])
#
#         total_duration = 0.0
#         for scenario in elements:
#             for step in scenario.get("steps", []):
#                 result = step.get("result", {})
#                 duration = result.get("duration", 0.0) or 0.0
#                 total_duration += float(duration)
#
#         ws.append([feature_name, feature_status, round(total_duration, 3)])
#
#     os.makedirs(os.path.dirname(excel_path), exist_ok=True)
#     wb.save(excel_path)
#     print(f"\nExcel report generated: {excel_path}")
#
#
# if __name__ == "__main__":
#     # Default: run all login features
#     tag = "@login"
#     if len(sys.argv) > 1:
#         tag = sys.argv[1]
#
#     reports_dir = "reports"
#     json_report = os.path.join(reports_dir, "behave_report.json")
#     excel_report = os.path.join(reports_dir, "login_report.xlsx")
#
#     os.makedirs(reports_dir, exist_ok=True)
#
#     # pretty -> console, json -> file (silent)
#     behave_args = [
#         "features",
#         "--tags", tag,
#         "-f", "pretty",
#         "-f", "json",
#         "-o", json_report,
#     ]
#
#     result = behave_main(behave_args)
#
#     # create Excel
#     generate_excel_report(json_report, excel_report)
#
#     # delete JSON – you only keep Excel
#     if os.path.exists(json_report):
#         os.remove(json_report)
#
#     sys.exit(result)
