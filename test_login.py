import sys
import urllib.request
from urllib.error import HTTPError
import http.cookiejar

# Setup cookie jar to handle the Flask session cookie (which holds the flash message)
cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
urllib.request.install_opener(opener)

url = 'http://127.0.0.1:5000/login'
data = urllib.parse.urlencode({'username': 'testuser@acmecorp.com', 'password': 'SuperSecretPassword123!'}).encode()
req = urllib.request.Request(url, data=data)

try:
    with urllib.request.urlopen(req) as response:
        content = response.read().decode('utf-8')
        # Check if the text "Invalid username or password" is in the HTML which means flash message worked
        if 'Invalid username or password' in content:
            print("Login test successful: captured credentials and redirected.")
            sys.exit(0)
        else:
            print("Login test failed: did not see expected flash message.")
            sys.exit(1)
except Exception as e:
    print(f"Login test failed with error: {e}")
    sys.exit(1)
