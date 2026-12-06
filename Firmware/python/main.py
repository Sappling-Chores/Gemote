import serial
import csv
import json
import os
import numpy as np
from pathlib import Path


from serial.tools import list_ports


PORT = "COM6"
BAUD = 115200


def get_file_dir():
  file_dir = Path(__file__).resolve().parent
  return file_dir



def get_json_data():
    json_data_file = get_file_dir() / "storage" / "data.json"
    with open(json_data_file, "r") as f:
        json_data = json.load(f)
        
    return json_data

    
    
def get_serial_data():
    try:
        with serial.Serial(PORT, BAUD, timeout=1) as ser:
            print(f"Listening on {PORT} at {BAUD} baud. Press Ctrl+C to stop.")
            S_number = 1
            
            while True:
                          
                line = ser.readline().decode("utf-8", errors="replace").strip().split(",")
                data = [item.strip() for item in line]
                raw = [data[0], data[1], data[2]]
                raw = [float(items) for items in raw]
                raw = np.array(raw)
                json_data = get_json_data()
                bias = np.array(json_data["bias"])
                difference_r_b = (raw - bias)
                m_inverse = json_data["M_inverse"]
                not_true_val =  difference_r_b @ m_inverse
                not_true_val = [round(x, 3) for x in not_true_val]
                true_val = m_inverse @ difference_r_b
                true_val = [round (y, 3) for y in true_val]
                print(f"Wrong: {not_true_val}")
                print(f"Write: {true_val}")
                
                calib_file = get_file_dir() / "storage" / "calibrated.csv"
                non_calib_file = get_file_dir() / "storage" / "non_calibrated.csv"
                with open(non_calib_file, "a", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(not_true_val)
                with open(calib_file, "a", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(true_val)
                

                
                
                  
    except serial.SerialException as e:
        print(f"Serial error: {e}")
    except KeyboardInterrupt:
        print("\nStopped.")
  
      
get_serial_data()
    