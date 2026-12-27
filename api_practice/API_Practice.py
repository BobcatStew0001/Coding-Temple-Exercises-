import requests



# r = requests.get('https://imgs.xkcd.com/comics/python.png')
# with open('comic.png', 'wb') as f:
#     f.write(r.content) Writes to Folder 
# print(r.status_code) expected 200
# print(r.ok) Returns True/False
# print(r.headers) Returns All the Headers

payload = {'username': 'Corey', 'password': 'testing'}
r = requests.post('https://httpbin.org/post', data=payload)
# print(r.url) Expected https://httpbin.org/get?page=2&count=25
r_dict = r.json()
# print(r_dict['form'])

r = requests.get("https://httpbin.org/basic-auth/corey/testing", auth=('corey', 'testing'))
# print(r) Expected: Response [200]
# print(r.text) Expected: {"authenticated": true,"user": "corey","authorized": true}

