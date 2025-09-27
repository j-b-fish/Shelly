#!/bin/bash

# Execute the curl command and collect the JSON output
response=$(curl -s -X POST -d '{"id":1,"method":"Switch.GetStatus","params":{"id":0}}' http://192.168.1.175/rpc)

# Display the JSON output in a readable format
echo "$response" | jq