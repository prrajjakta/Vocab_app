from pprint import pprint 

import requests

word = input("Word: ")
r = requests.get(f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}")
data = r.json()

# print(r)
# pprint(data)
# print(r.status_code)
# pprint([data]["word"])
# print([data]["phonetic"])
# print([data]["meanings"][0]) 

print(data[0]["word"])
print(data[0]["phonetic"])
print(data[0]["meanings"][0]["definitions"][0]["definition"])