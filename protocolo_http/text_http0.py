import requests
url = 'https://httpbin.org'
r=requests.get('https://httpbin.io/')
r = requests.get(url)
print(r.status_code)
print(url)
print(r.headers["Content-Type"])
print (r)
