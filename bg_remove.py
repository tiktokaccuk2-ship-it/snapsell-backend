import requests

def remove_bg(image_bytes):
    requests.post(
        "https://api.remove.bg/v1.0/removebg",
        files={"image_file": image_bytes},
        headers={"X-Api-Key": "PUT_YOUR_API_KEY_HERE"},
    )
