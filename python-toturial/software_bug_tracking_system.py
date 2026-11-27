# Software Bug Tracking System 

projectName = input("Please enter the project name: ")
bugID = input("Please enter the bug ID: ")
bugDescription = input("Please enter the bug description: ")

severity = float(input("Please enter the bug severity score (1-5): "))
estimatedHours = float(input("Please enter the estimated hours required to fix the bug: "))
hourlyRate = float(input("Please enter the developer's hourly rate: "))
reproducible = input("Is the bug reproducible? (yes or no): ").lower() == "yes"

fixingCost = estimatedHours * hourlyRate
testingHours = estimatedHours * 0.25
totalEstimatedHours = estimatedHours + testingHours
totalEstimatedCost = totalEstimatedHours * hourlyRate
 
# Output the formatted report
print(f"""Bug Report for Project: {projectName}, Bug ID: {bugID}, 
      Description: {bugDescription}, Severity: {severity}, 
      Estimated Hours: {estimatedHours:.2f}, Hourly Rate: {hourlyRate:.2f},
      Reproducible: {reproducible}, Fixing Cost: {fixingCost:.2f}, 
      Testing Hours: {testingHours:.2f},
      Total Estimated Hours: {totalEstimatedHours:.2f}, 
      Total Estimated Cost: {totalEstimatedCost:.2f}""")