import datetime
import os
now = datetime.datetime.now()

formatted_date = now.strftime("%d-%m-%Y %H:%M:%S")
print("Current date and time:", formatted_date)

deadline = now + datetime.timedelta(days=2)

print("Assignment deadline:", deadline.strftime("%d-%m-%Y %H: %M: %S"))

if not os.path.exists("practice_folder"): 
    os.makedirs("practice_folder")
    print("Directory created sucessfully.")
else:
    print("Directory already exist.")
      
