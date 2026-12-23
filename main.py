import requests
import json



while True:
    word = input("Enter a word (or say 'stop'): ").strip().lower()
    if word == "stop":
        break
    elif word == "":
        continue

    try:
        r = requests.get(f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}", timeout=5)

        if r.status_code == 200:
            data = r.json() 
            print(data[0]["word"])
            print(data[0].get("phonetic", "No Phonetic Available!😕"))
            print(data[0]["meanings"][0]["definitions"][0]["definition"])
        elif r.status_code == 404:
            print("Word Not Found!!🤔")
        else:
            print(f"Error {r.status_code}😵‍💫! Please try again.")

    except requests.exceptions.ConnectionError:
        print("Please connect to the internet")

    except requests.exceptions.Timeout:
        print("The request timed out! Please try again.")

    except requests.exceptions.RequestException:
        print("Unexpected error occurred: Please try again.")