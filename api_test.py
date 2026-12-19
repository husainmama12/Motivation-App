import requests
def get_quote():
    try:
        response = requests.get(
            "https://zenquotes.io/api/random",
            timeout=1
        )

        data = response.json()

        quote = data[0]["q"]
        author = data[0]["a"]

        return quote, author
    except:
        return "Unable to fetch quote. Check your internet!", "System" 