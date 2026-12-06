import csv
import numpy as np
from pathlib import Path
import json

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
    
def read_data_json():
  json_storage = "data.json"
  data_file = get_storage_dir() / json_storage
  
  with open(data_file, "r") as f:
    json_data = json.load(f)
    
  return json_data


def scale_matrix():
  json_data = read_data_json()
  
  s_x = np.array([json_data["s_x"]])
  s_y = np.array([json_data["s_y"]])
  s_z = np.array([json_data["s_z"]])
  
  m = np.vstack((s_x, s_y, s_z))
  m = np.transpose(m)
  print(m)
  
  m_inverse = np.linalg.inv(m)
  
  
  json_data.update({
    "M": m.tolist(),
    "M_inverse": m_inverse.tolist()
  })
  
  write_data_json(json_data)
  
  print(m_inverse) 
  print("=====") 
  print(m @ m_inverse)

scale_matrix()