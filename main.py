import requests

while True:
    word = input("Enter a word (or say 'stop'): ").strip().lower()
    if word == "stop":
        break
    elif word == "":
        continue

    try:
        r = requests.get(f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}")
        if r.status_code != 200:
            print("Word Not Found!!")
        else:
            data = r.json() 
            print(data[0]["word"])
            print(data[0]["phonetic"])
            print(data[0]["meanings"][0]["definitions"][0]["definition"])

    except requests.exceptions.ConnectionError:
        print("Please connect to internet")