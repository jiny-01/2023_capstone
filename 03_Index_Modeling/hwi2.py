import csv

def convert_calvin_to_celsius(calvin):
    return calvin - 273.15

def generate_new_csv(input_file, output_file):
    with open(input_file, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)  # Read the header row
        rows = list(reader)  # Read the remaining rows

    converted_rows = []
    for row in rows:
        filename = row[0]
        calvin = float(row[1])
        celsius = convert_calvin_to_celsius(calvin)
        value = 1 if celsius >= 33 else 0
        converted_rows.append([filename, celsius, value])

    with open(output_file, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Filename', 'Temperature (Celsius)', 'Value'])
        writer.writerows(converted_rows)

# 사용 예시
input_filename = 'C:/Temp/t2m/temp_re/2003_2021_berlin_maxtemp.csv'
output_filename = 'C:/Temp/berlin/hwi_berlin.csv'
generate_new_csv(input_filename, output_filename)
