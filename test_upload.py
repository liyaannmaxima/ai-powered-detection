import urllib.request
import os

boundary = '----FormBoundary7MA4YWxkTrZu0gW'
filepath = r'c:\Users\annli\OneDrive\Desktop\ai-powered\ai-media-detection\uploads\arora.jpg'
filename = os.path.basename(filepath)

with open(filepath, 'rb') as f:
    file_data = f.read()

body = (
    ('--' + boundary + '\r\n'
     'Content-Disposition: form-data; name="file"; filename="' + filename + '"\r\n'
     'Content-Type: image/jpeg\r\n\r\n').encode()
    + file_data
    + ('\r\n--' + boundary + '--\r\n').encode()
)

req = urllib.request.Request(
    'http://127.0.0.1:5000',
    data=body,
    headers={'Content-Type': 'multipart/form-data; boundary=' + boundary}
)

try:
    resp = urllib.request.urlopen(req, timeout=15)
    print('SUCCESS! Status:', resp.status)
    print('Final URL:', resp.url)
except urllib.error.HTTPError as e:
    print('HTTPError:', e.code, e.reason)
    print(e.read(1000).decode(errors='replace'))
except Exception as ex:
    print('Error:', type(ex).__name__, ex)
