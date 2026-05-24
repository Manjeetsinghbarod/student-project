print("===================================")
print(" APPLICATION MONITORING SYSTEM ")
print("===================================")

application_status = "RUNNING"

cpu_usage = 35
memory_usage = 45

print("\nChecking Application Status...\n")

print("Application Status :", application_status)
print("CPU Usage          :", cpu_usage, "%")
print("Memory Usage       :", memory_usage, "%")

if application_status == "RUNNING":
    print("\nSystem Healthy")
else:
    print("\nSystem Failure Detected")

print("\nMonitoring Completed Successfully")
print("===================================")