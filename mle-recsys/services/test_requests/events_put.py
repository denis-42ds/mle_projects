import requests

events_store_url = "http://127.0.0.1:8020"

headers = {'Content-type': 'application/json', 'Accept': 'text/plain'}

# Список событий для пользователя 1127794
events_list = [17245]

for event in events_list:
    params = {"user_id": 1127794, "item_id": event}
    resp = requests.post(events_store_url + "/put", headers=headers, params=params)
    
    if resp.status_code == 200:
        result = resp.json()
        print(result)
    else:
        print(f"Failed to save event {event} for user 1127794. Status code: {resp.status_code}")

