#create prompt so that user can input string for astronauts name

role = "astronaut" #prefix 
prefix = role.upper() + "_" #uppercases role variable 

full_name = input("Type astronauts full name: ") #input prompt takes any string 
processed_name = prefix + full_name.upper().replace(' ' , "_") #takes full name and prefix converts to processed name prefix + UPPERCASE (string)



print("Original Name: " + full_name) #prints user original input
print(("Processed Name: " + processed_name))  #prints users processed name


