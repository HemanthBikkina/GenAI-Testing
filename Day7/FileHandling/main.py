import  json


# Create data
test_cases={
    "Id":"TC_001",
    "Title":"Verify Login Success",
    "Preconditions":"User should be registered",
    "Steps":"\n1. Open the application\n2. Enter valid credentials\n3. Click on login button",
    "Expected Result":"User should be logged in successfully"
}

#Store the Data in the Json File
with open("test.json","w") as file:
    json.dump(test_cases,file,indent=4)

print("Data Stored in the Json File Successfully")

#Load the Data from the Json File
with open("test.json","r") as file:
    data=json.load(file)
print("Data Loaded from the Json File Successfully")
#Print the Data
#print(data) 
print("Test Cases:")
print("Id:",data["Id"])
print("Title:",data["Title"])
print("Preconditions:",data["Preconditions"])
print("Steps:",data["Steps"])
print("Expected Result:",data["Expected Result"])