server_info = {
    "id" : 101 ,
    "ip_address" : "192.168.1.1",
    "state" : "active",
    "tags" : {
        "environmemnt" : "production",
        "owner" : "admin"
    }
}

print("Server ID:", server_info["id"])
instance_type = server_info.get("instance_type", "t2.micro")# we are using the get method to retrieve the value of the "instance_type" key from the server_info dictionary. If the key does not exist, it will return the default value "t2.micro".
print("Instance Type:", instance_type)
server_info["state"] = "inactive"
print("Updated Server State:", server_info["state"])
server_info["tags"]["region"] = "us-east-1"
print("Server Info:", server_info)
for item_tuple in server_info.items():
    print(item_tuple)
    key, value = item_tuple
    print(f" - Key: {key}, Value: {value}")