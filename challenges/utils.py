def dict_from_file(input_path):
  row, array = 0, []
  with open(input_path) as f:
    for line in f:
      array.append([num for num in line[:-1]])
      row +=1

  return array

def is_valid(point, dict):
    return point[0] >= 0 and point[1] >= 0 and point[0] < len(dict) and point[1] < len(dict[0])