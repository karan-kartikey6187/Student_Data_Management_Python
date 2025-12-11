import json
def save_data_opration(json_file,students_data):
    try:
        with open(json_file, "w") as f:
            f.write(json.dumps(students_data, indent=4))
    except Exception:
        print("System is busy! Please try again shortly.")
        