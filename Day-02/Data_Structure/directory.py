dict={
    "name":"Nilesh",
    "Job-Profile":"DevOps Engineer",
}
print(type(dict))

print(dict)



# 1] Print only dictionary values
for key,value in dict.items():
    print(value)

print(dir(dict))

# 2]  update the dictionary values
dict.update({
    "age":25
})

print(dict)


api_data = {
    "user": {
        "name": "Nilesh",
        "age": 24,
        "city": "Sholapur",
        "skills": ["Docker", "Kubernetes", "Jenkins"]
    },
    "repos": 15,
    "status": "active"
}

print(api_data)
print(api_data["user"]["name"])
print(dir(api_data))




crypto_data = {
    'bitcoin': {'usd': 95000},
    'ethereum': {'usd': 3200},
    'tether': {'usd': 1.00}
}

print(crypto_data)

for coins,details in crypto_data.items():
    price=details['usd']
    print(f"{coins}:${price}")







