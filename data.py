import requests
parameter={
    "type":"boolean",
    "amount":10,
    "category":18
}
response = requests.get(url="https://opentdb.com/api.php", params=parameter)
response.raise_for_status()
info = response.json()
question_data =info["results"]
