import json
import os
def write(json_file):
    try: 
        if not os.path.exists(json_file):
            with open(json_file, "w") as f:
                f.write("[]")
    except Exception:            
         print("System is busy! Please try again shortly.")
            

def read(json_file):
    try:
        with open(json_file, "r") as f:
            return json.loads(f.read())
    except Exception:
         print("System is busy! Please try again shortly.")
    

def write_json(json_file,student_list):
    try:
        with open(json_file,'w') as file:
                    file.write(json.dumps(student_list,indent=4))
    except Exception:
         print("System is busy! Please try again shortly.")
                