results=["Pass","Fail","Pass","Pass"]
results.append("Fail")
print("length:",len(results),"FailCount:",results.count("Fail"))
parts="TC_LOGIN_001".split("_")
print(parts,parts[1])
env=("Staging","chrome",120)# tuple
env[0]="production" # tuple is immutable