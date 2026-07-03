server_name = "webserver01"
cpu = 4
memory_gb = 8.4
disk_total_gb = 500
disk_used_gb = 300

disk_usage_percentage = (disk_used_gb / disk_total_gb) * 100
print(disk_usage_percentage)
summary = f"Server: {server_name}, CPU: {cpu} cores, Memory: {memory_gb} GB, Disk Usage: {disk_used_gb}/{disk_total_gb} GB ({disk_usage_percentage:.2f}%)"
print(summary)
log_entry = "  INFO: User 'admin' logged in successfully.  \n"
parts = log_entry.strip().split(':')
message_text = parts[1].strip()
print(message_text)