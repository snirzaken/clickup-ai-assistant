import requests
import json

# נטען את המפתח האישי של המשתמש
with open("user_config.json") as f:
    USER_CONFIG = json.load(f)

CLICKUP_API_KEY = USER_CONFIG["CLICKUP_API_KEY"]
CLICKUP_TEAM_ID = USER_CONFIG["CLICKUP_TEAM_ID"]

HEADERS = {"Authorization": CLICKUP_API_KEY}

def get_new_open_tasks():
    url = f"https://api.clickup.com/api/v2/team/{CLICKUP_TEAM_ID}/task"
    response = requests.get(url, headers=HEADERS)
    if response.ok:
        return response.json().get("tasks", [])
    print("Error fetching tasks:", response.text)
    return []

def get_task_description(task):
    return task.get("description", "")

def get_ppt_attachment_url(task):
    attachments = task.get("attachments", [])
    for att in attachments:
        if att.get("extension", "").lower() == "pptx":
            return att.get("url")
    return None

def download_ppt_file(url, destination="attachment.pptx"):
    r = requests.get(url)
    with open(destination, 'wb') as f:
        f.write(r.content)
    return destination

def post_answer_to_task(task_id, answer):
    url = f"https://api.clickup.com/api/v2/task/{task_id}/comment"
    payload = {"comment_text": answer}
    response = requests.post(url, headers=HEADERS, json=payload)
    if response.ok:
        print(f"✅ Posted comment to task {task_id}")
    else:
        print(f"❌ Failed to post comment: {response.text}")
