import requests
response = requests.post(
        'https://api.remove.bg/v1.0/removebg',
        files={'image_file': open("temp.jpg", 'rb')},
        data={'size': 'auto'},
        headers={'X-Api-Key': 'REMOVED_BG_KEY'},
    timeout=60)
if response.status_code == requests.codes.ok:
        with open('nobackground.jpg', 'wb') as out:
            out.write(response.content)
else:
        print("Error:", response.status_code, response.text)
