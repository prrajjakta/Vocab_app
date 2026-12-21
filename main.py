import requests

# from pprint import pprint 

# word = input("Word: ")
# r = requests.get(f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}")
# data = r.json()

# # print(r)
# # pprint(data)
# # print(r.status_code)
# # pprint([data]["word"])
# # print([data]["phonetic"])
# # print([data]["meanings"][0]) 

# if r.status_code != 200:
#     print("Word Not Found!!")
# else:
#     print(data[0]["word"])
#     print(data[0]["phonetic"])
#     print(data[0]["meanings"][0]["definitions"][0]["definition"])



while True:
    word = input("Enter a word (or say 'stop'): ").strip().lower()
    if word == "stop":
        break
    elif word == "":
        continue

    r = requests.get(f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}")
    if r.status_code != 200:
        print("Word Not Found!!")
    else:
        data = r.json() 
        print(data[0]["word"])
        print(data[0]["phonetic"])
        print(data[0]["meanings"][0]["definitions"][0]["definition"])