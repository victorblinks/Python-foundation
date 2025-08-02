ports = {80, 443,  8443}
print(ports)

# add port 8000 to ports
ports.add(8000)
print(ports)

# discard port 220
ports.discard(8080) # this will not raise an error if 220 is not in the list 
print(ports)

# remove port 220 in the list 
ports.remove(80) # This will bring out an eror message when 220 is not in the list                                                                                                                                                                               
print(ports)

# pop a random port
random_port = ports.pop() # this will remove and return a random port from the set
print(f"randomly removed part:" , {random_port})