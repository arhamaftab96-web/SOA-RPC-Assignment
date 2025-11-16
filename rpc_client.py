import xmlrpc.client

proxy = xmlrpc.client.ServerProxy("http://127.0.0.1:8000/")

print("Requesting remote method...")
response = proxy.greet("Ali")
print("Response from Server:", response)