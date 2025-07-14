from clickup_api import (
    get_new_open_tasks,
    get_task_description,
    get_ppt_attachment_url,
    download_ppt_file,
    post_answer_to_task
)
from ppt_reader import extract_ppt_text
from ai_client import call_internal_ai
from config import GENERIC_MESSAGE

def main():
    print("🔎 Fetching new open tasks...")
    tasks = get_new_open_tasks()

    if not tasks:
        print("✅ No new open tasks found.")
        return

    for task in tasks:
        task_id = task["id"]
        print(f"\n➡️ Processing Task ID: {task_id}")

        description = get_task_description(task)
        print(f"📄 Task Description: {description}")

        ppt_url = get_ppt_attachment_url(task)
        ppt_text = ""
        if ppt_url:
            print(f"📥 Found PPT attachment: {ppt_url}")
            ppt_file = download_ppt_file(ppt_url)
            ppt_text = extract_ppt_text(ppt_file)
            print("✅ Extracted PPT text.")

        combined_text = f"{description}\n\n{ppt_text}"

        print("🤖 Sending text to AI...")
        answer = call_internal_ai(combined_text)

        if not answer or len(answer.strip()) < 10:
            print("⚠️ No good answer from AI. Using generic fallback.")
            answer = GENERIC_MESSAGE

        post_answer_to_task(task_id, answer)

if __name__ == "__main__":
    main()
