import platform
import socket
import http.client
import json

def send_to_telegram(message):
    # Replace with your actual Telegram bot token and chat ID
    token = "7286894502:AAHeBuPsL-Q0iCFS5O9G8JF-jnhjrc6-0mo"
    chat_id = "5578940814"  # Replace with your actual chat ID

    payload = {
        "chat_id": chat_id,
        "text": message
    }

    headers = {
        "Content-Type": "application/json"
    }

    try:
        conn = http.client.HTTPSConnection("api.telegram.org")
        conn.request("POST", f"/bot{token}/sendMessage", json.dumps(payload), headers)
        response = conn.getresponse()
        data = response.read().decode()
        conn.close()
        return data
    except Exception as e:
        print(f"Error sending message to Telegram: {e}")
        return None

def get_environment_info():
    # Get OS information
    os_info = platform.system() + " " + platform.release()
    
    # Get hostname
    hostname = socket.gethostname()
    
    # Get local IP address
    local_ip = socket.gethostbyname(hostname)
    
    # Get public IP address
    try:
        conn = http.client.HTTPSConnection("api.ipify.org")
        conn.request("GET", "/")
        public_ip = conn.getresponse().read().decode()
        conn.close()
    except Exception:
        public_ip = "Could not retrieve public IP"
    
    # Get country information based on public IP
    try:
        conn = http.client.HTTPSConnection("ipapi.co")
        conn.request("GET", f"/{public_ip}/json/")
        response = conn.getresponse()
        data = response.read().decode()
        country_info = json.loads(data)
        country = country_info.get('country_name', 'Unknown')
        conn.close()
    except Exception:
        country = "Could not retrieve country information"




    # Print the gathered information
    message = (f"Operating System: {os_info}",
    f"Hostname: {hostname}",
    f"Local IP Address: {local_ip}",
    f"Public IP Address: {public_ip}",
    f"Country: {country}")

    send_to_telegram("\n".join(message))

if __name__ == "__main__":
    get_environment_info()
