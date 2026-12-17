print("Task 1")
#1.Take "Cart Total Wrong " and print it trimmed and in upper case
title="Cart Total Wrong"
clean=title.split()
print(" ".join(clean).upper())
print("2nd task")
#2. From BUG_2027_0457",slice out the year anad number
bug="BUG_2027_0457"
print(bug[:3])
print("Task 3")
#3.Make a list of 6 results; print how many passed and the pass percentage 
results=["Pass","Fail","Pass","Pass","Fail","Pass"]
pass_count=results.count("Pass")
print("Pass Count:",pass_count)
print("Pass Percentage:",(pass_count/len(results))*100)
print("Task 4")
#4Check whether the answer "Fees are due on 10 january" contains "10 january" print pass or fail

answer ="Fees are due on 10 january"
if "10 january" in answer:
    print("Pass")
else:
    print("Fail")
print("Task 5")
 #5.Split "REQ-03,REQ-04,REQ-05" into a list and print each Id with its position
req_ids=("REQ-03,REQ-04,REQ-05")
req_list=req_ids.split(",")
for i, req in enumerate(req_list):
    print(f"Position {i}: {req}")