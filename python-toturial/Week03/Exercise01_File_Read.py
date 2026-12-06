### Readlines
def read_file01():
    data = open("junk.txt") # Default is open for reading
    for line in data: # Processes file line by line
        print(line[0:-1]) # Print the line without its final \n char
    data.close() # Do not need the file anymore
    
#read_file01()

def read_file_as_list_lines():
    data = open("junk.txt") # Default is open for reading
    lines = data.readlines() # Get a list of all the lines in the file
    for line in lines:
        print(line[0:-1]) # Print the line without its final \n char
    data.close()
    
#read_file_as_list_lines()

def read_file_for_data_processing():
    # Data format: 8   14  12  18.9
    infile = open("mean_temperature.txt", "r")
    mean_temps = []
    for line in infile:
        print(f"{line}:::")
        data = line.split(' ') # splits at every individual space
        print(f"{data}:::")
        mean_temp = float(data[3])
        mean_temps.append(mean_temp)
    print(max(mean_temps))
    infile.close()

#read_file_for_data_processing()

def read_file_and_process_with_Algorithm():
    with open("christchurch_sunshine.csv", encoding="utf-8") as file:
        line = file.readline()
        while line and line.strip():
            line = file.readline()
        file.readline()  # Skip the section heading.
        file.readline()  # Skip the column header.
        for line in file:
            if not line.strip():
                break
            fields = line.strip().split(",")
            date = fields[1]
            print(int(date[4:6]), int(date[6:8]), float(fields[3]))
        
# read_file_and_process_with_Algorithm()

def process_data_line(line) :
    fields = line.strip().split(",")
    date = fields[1]
    month = int(date[4:6])
    day = int(date[6:8])
    sunshine = float(fields[3])
    print(month, day, sunshine)

with open("christchurch_sunshine.csv", encoding="utf-8") as file:
    # Read through the station information until the first blank line.
    line = file.readline()
    while line and line.strip():
        line = file.readline()

    file.readline()
    file.readline()

    # Skip the section heading.
    # Skip the column header.
    for line in file:
        if not line.strip():
            break
        process_data_line(line)

#### Writelines
# Example 1: Write all strings on one line.
def writelines_without_newline():
    lines = ["First line", "Second line", "Third line"]
    with open("without_newlines.txt", "w", encoding="utf-8") as file:
        file.writelines(lines)
        print(f"Write lines to txt!")
#writelines_without_newline()

def writelines_with_newline():
    lines = ["First line\n", "Second line\n", "Third line\n"]
    with open("with_newlines.txt", "w", encoding="utf-8") as file:
        file.writelines(lines)
        print(f"Write lines to txt!")
        
#writelines_with_newline()

def write_to_csv():
    with open("christchurch_sunshine.csv", encoding="utf-8") as file:
    # Read through the station information until the first blank line.
        lines = file.readlines()
    first_row = 6
    with open("sunshine_output.csv", "w", encoding="utf-8") as output:
        output.write("month,day,sunshine_hours\n")
        for line in lines[first_row:]:
            if line.strip() == "":
                break
            fields = line.strip().split(",")
            date = fields[1]
            month = int(date[4:6])
            day = int(date[6:8])
            sunshine = float(fields[3])
            output.write(f"{month},{day},{sunshine:.3f}\n")
#write_to_csv()

def loop_example():
    names = ["Ana", "Lord", "Ian", "Greg"]
    names.append("Mia")
    for name in names:
        print(f"Hi {name}")
#loop_example()

def text_file_lab():
    with open("demo_file.txt", encoding="utf-8-sig") as source:
        lines = source.readlines()
    for line in lines[:5]:
            print(line)
    fairy_count=0
    for line in lines:
        if line.lower().strip().find("fairy") > -1:
            fairy_count+=1 # ++fairy_count: Python doesn't have ++
    print(f"Line contains fairy count: {fairy_count}")
    with open("summary.txt", "w", encoding="utf-8") as output:
        output.write(f"Lines containing 'fairy': {fairy_count}")
    
#text_file_lab()

def set_operation():
    farmyard_animals = {"goat", "dog", "pig"}
    household_pets = {"goldfish", "gerbil", "cat", "dog"}
    print(f"Union: {farmyard_animals.union(household_pets)}")
    print(f"Intersection: {farmyard_animals.intersection(household_pets)}")
    print(f"Difference: {farmyard_animals.difference(household_pets)}")
    print(f"symmetric_difference: {farmyard_animals.symmetric_difference(household_pets)}")
    
set_operation()