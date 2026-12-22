#Array data need to store in a json file
import json
n=int(input("Enter the number of test cases:"))
test_cases=[]
for i in range(n):
    test_case={}
    test_case["Id"]=input("Enter the Test Case Id:")
    test_case["Title"]=input("Enter the Test Case Title:")  
    test_case["Preconditions"]=input("Enter the Test Case Preconditions:")
    test_case["Steps"]=input("Enter the Test Case Steps:")
    test_case["Expected Result"]=input("Enter the Test Case Expected Result:")
    test_cases.append(test_case)

#Store the dataa in the json
with open("test1.json","w") as file:
    json.dump(test_cases,file,indent=4)
print("Data Stored in the Json File Successfully")

#Load the data from the json file
with open("test1.json","r") as file:
    data=json.load(file)
#Print the data
print("Data Loaded from the Json File Successfully")
print("Test Cases:")
for i in range(len(data)):
    print("Id:",data[i]["Id"])
    print("Title:",data[i]["Title"])
    print("Preconditions:",data[i]["Preconditions"])
    print("Steps:",data[i]["Steps"])
    print("Expected Result:",data[i]["Expected Result"])
    print("\n")