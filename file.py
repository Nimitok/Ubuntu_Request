import os
import requests
from urllib.parse import urlparse

def fetch_image():
    print("Ubuntu Wisdom: I am because we are 🌍")
    url = input("Please enter the URL of the image you want to fetch: ").strip()

    # Directory name
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)  # Community: prepare space for sharing

    try:
        # Respect: connect and fetch with care
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # raises HTTPError if status != 200

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Generate fallback filename if URL has no basename
        if not filename:
            filename = "fetched_image.jpg"

        # Full save path
        filepath = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully fetched and saved as: {filepath}")

    except requests.exceptions.MissingSchema:
        print("⚠️ Invalid URL. Please include http:// or https://")
    except requests.exceptions.HTTPError as http_err:
        print(f"⚠️ HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as err:
        print(f"⚠️ An error occurred: {err}")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")

if __name__ == "__main__":
    fetch_image()
