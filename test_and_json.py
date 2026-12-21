sample_data = {
    "topic": "Favorite Book",
    "title": "Rich Dad Poor Dad",
    "year": 2021,
    "have_read": False,
    "genres": ["thriller", "romance", "drama"],
    "author": {
        "name": "Praju",
        "birth_year": 2005
    }
}

print(sample_data["author"]["name"])
print(sample_data["genres"][0])
# print(sample_data["publisher"])
# print(sample_data["genres"][5])
print(sample_data["have_read"])