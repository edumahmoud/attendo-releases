import json, os, urllib.request
name = os.environ.get("VERSION_NAME", "")
# Data-only on purpose: the app shows the one "update available" notification itself (same id as its background check),
# so a device never gets this push plus a second, system-drawn one.
body = {"message": {"topic": "updates",
  "data": {"kind": "update", "versionName": str(name)},
  "android": {"priority": "HIGH"}}}
req = urllib.request.Request(f"https://fcm.googleapis.com/v1/projects/{os.environ['FCM_PROJECT_ID']}/messages:send",
  data=json.dumps(body).encode(), headers={"Authorization": "Bearer " + os.environ["ACCESS_TOKEN"], "Content-Type": "application/json"})
try:
    print(urllib.request.urlopen(req).read().decode())
except urllib.error.HTTPError as e:
    print(e.code, e.read().decode()); raise
