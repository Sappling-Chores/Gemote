import csv
import json
import numpy as np
import math
from pathlib import Path


def get_file_dir():
  file_dir = Path(__file__).resolve().parent
  print(file_dir)
  return file_dir

def get_storage_dir():
  storage_path = get_file_dir() / "storage"
  return storage_path


def write_data_json(data):
  json_storage = "data.json"
  data_file = get_storage_dir() / json_storage
  
  with open(data_file, "w") as f:
    json.dump(data, f, indent=4)

z_up = "acc_z_up.csv"

def get_csv_avg(file_name=None):
  try:
    file_path = get_storage_dir() / file_name
    sum = np.zeros(3)
    with open(file_path, "r") as f:
      reader = csv.reader(f)
      for row in reader:
        try:
          row = [float(items) for items in row]
          if row[0] > 200:
            arr = np.array([row[1], row[2], row[3]])
            print(np.shape(arr))
            sum += arr
            print(sum)
        except Exception as e:
          print(f"csv_data_error: {e}")
    avg = sum * (1/3000)
    return avg
  
  except Exception as e:
    print(f"csv_data_error: {e}")
    return None

def edit_json():
  storage_file = ["acc_x_up.csv", "acc_x_down.csv", "acc_y_up.csv", "acc_y_down.csv", "acc_z_up.csv", "acc_z_down.csv"]
  
  json_storage = "data.json"
  data_file = get_storage_dir() / json_storage
  
  x_up_avg = get_csv_avg(storage_file[0]).tolist()
  x_down_avg = get_csv_avg(storage_file[1]).tolist()
  y_up_avg = get_csv_avg(storage_file[2]).tolist()
  y_down_avg = get_csv_avg(storage_file[3]).tolist()
  z_up_avg = get_csv_avg(storage_file[4]).tolist()
  z_down_avg = get_csv_avg(storage_file[5]).tolist()
  
  with open(data_file, "r") as f:
    json_data = json.load(f)
    
  json_data.update(
    {
      "avg_x_up": x_up_avg,
      "avg_x_down": x_down_avg,
      "avg_y_up": y_up_avg,
      "avg_y_down": y_down_avg,
      "avg_z_up": z_up_avg,
      "avg_z_down": z_down_avg  
      }
  )
  
  
  with open(data_file, "w") as f:
    json.dump(json_data, f, indent=4)
    
    
edit_json()

def calc_b_s():
    
  json_storage = "data.json"
  data_file = get_storage_dir() / json_storage
  with open(data_file, "r") as f:
    json_data = json.load(f)
  raw_x_up = np.array(json_data["avg_x_up"])
  raw_x_down = np.array(json_data["avg_x_down"])
  raw_y_up = np.array(json_data["avg_y_up"])
  raw_y_down = np.array(json_data["avg_y_down"])
  raw_z_up = np.array(json_data["avg_z_up"])
  raw_z_down = np.array(json_data["avg_z_down"])
  
  bias_x = ((raw_x_up + raw_x_down)/2).tolist()
  bias_y = ((raw_y_up + raw_y_down)/2).tolist()
  bias_z = ((raw_z_up + raw_z_down)/2).tolist()
  
  scale_x = ((raw_x_up-raw_x_down)/2).tolist()
  scale_y = ((raw_y_up - raw_y_down)/2).tolist()
  scale_z = ((raw_z_up - raw_z_down)/2).tolist()
  
  json_data.update({
    "b_x": bias_x,
    "b_y": bias_y,
    "b_z": bias_z,
    "s_x": scale_x,
    "s_y": scale_y,
    "s_z": scale_z
  })
  
  write_data_json(json_data)
  
calc_b_s()
  
  
  
  

    

  
  