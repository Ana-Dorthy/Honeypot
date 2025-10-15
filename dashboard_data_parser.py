# Import library dependencies.
import pandas as pd
import re
import requests

# This file parses the various log files. The log files have different "formats" or information provided, so needed to create unique parsers for each.
# Each of these parsers takes the log file, gathers the specific information provided in the log, then returns the data in columns/rows Pandas dataframe type.

# Parser for the creds file. Returns IP Address, Username, Password.
def parse_creds_audits_log(creds_audits_log_file):
    data = []

    try:
        with open(creds_audits_log_file, 'r') as file:
            for line in file:
                line = line.strip()
                if not line:  # Skip empty lines
                    continue
                
                parts = line.split(', ')
                if len(parts) >= 3:  # Ensure we have at least 3 parts
                    ip_address = parts[0]
                    username = parts[1]
                    password = parts[2] if parts[2] else ""  # Handle empty password
                    data.append([ip_address, username, password])
                elif len(parts) == 2:  # Handle case with only IP and username
                    ip_address = parts[0]
                    username = parts[1]
                    password = ""
                    data.append([ip_address, username, password])
    except FileNotFoundError:
        # Return empty dataframe if file doesn't exist
        pass

    df = pd.DataFrame(data, columns=["ip_address", "username", "password"])
    return df

# Parser for commands entered during SSH session.
def parse_cmd_audits_log(cmd_audits_log_file):

    data = []
    
    try:
        with open(cmd_audits_log_file, 'r') as file:
            for line in file:
                line = line.strip()
                if not line:  # Skip empty lines
                    continue
                    
                # Regular expression to extract IP address and command
                # Handle both formats: "Command b'cmd'executed by IP" and "Command 'cmd' executed by IP"
                pattern1 = re.compile(r"Command b'([^']*)'executed by (\d+\.\d+\.\d+\.\d+)")
                pattern2 = re.compile(r"Command '([^']*)' executed by (\d+\.\d+\.\d+\.\d+)")
                
                match1 = pattern1.search(line)
                match2 = pattern2.search(line)
                
                if match1:
                    command, ip = match1.groups()
                    data.append({'IP Address': ip, 'Command': command})
                elif match2:
                    command, ip = match2.groups()
                    data.append({'IP Address': ip, 'Command': command})
    except FileNotFoundError:
        # Return empty dataframe if file doesn't exist
        pass
    
    df = pd.DataFrame(data) 
    return df

# Parser for HTTP audit log. Returns IP Address, Username, Password.
def parse_http_audits_log(http_audits_log_file):
    data = []
    
    try:
        with open(http_audits_log_file, 'r') as file:
            lines = file.readlines()
            i = 0
            while i < len(lines):
                line = lines[i].strip()
                if not line:  # Skip empty lines
                    i += 1
                    continue
                
                # Parse HTTP audit log format: "Client with IP Address: X.X.X.X entered\n Username: username, Password: password"
                if "Client with IP Address:" in line and "entered" in line:
                    # Extract IP address
                    ip_start = line.find("Client with IP Address: ") + len("Client with IP Address: ")
                    ip_end = line.find(" entered")
                    ip_address = line[ip_start:ip_end]
                    
                    # Check next line for username and password
                    if i + 1 < len(lines):
                        next_line = lines[i + 1].strip()
                        if "Username: " in next_line and "Password: " in next_line:
                            # Extract username and password
                            username_start = next_line.find("Username: ") + len("Username: ")
                            password_start = next_line.find("Password: ") + len("Password: ")
                            username = next_line[username_start:password_start - len(", Password: ")]
                            password = next_line[password_start:]
                            
                            data.append([ip_address, username, password])
                            i += 2  # Skip both lines
                            continue
                i += 1
    except FileNotFoundError:
        # Return empty dataframe if file doesn't exist
        pass
    
    df = pd.DataFrame(data, columns=["ip_address", "username", "password"])
    return df

# Calculator to generate top 10 values from a dataframe. Supply a column name, counts how often each value occurs, stores in "count" column, then return dataframe with value/count.
def top_10_calculator(dataframe, column):
    top_10_df = None
    
    for col in dataframe.columns:
        if col == column:
            top_10_df = dataframe[column].value_counts().reset_index().head(10)
            top_10_df.columns = [column, "count"]
            break
    
    # Return empty dataframe if column not found
    if top_10_df is None:
        top_10_df = pd.DataFrame(columns=[column, "count"])

    return top_10_df

# Takes an IP address as string type, uses the Cleantalk API to look up IP Geolocation.
def get_country_code(ip):

    data_list = []
    # According to the CleanTalk API docs, API calls are rate limited to 1000 per 60 seconds.
    url = f"https://api.cleantalk.org/?method_name=ip_info&ip={ip}"
    try:
        response = requests.get(url, timeout=5)
        api_data = response.json() if response.content else {}
        if response.status_code == 200:
            data = api_data
            ip_data = data.get('data', {}) if isinstance(data, dict) else {}
            country_info = ip_data.get(ip, {}) if isinstance(ip_data, dict) else {}
            country_code = country_info.get('country_code') or 'UNK'
            data_list.append({'IP Address': ip, 'Country_Code': country_code})
        elif response.status_code == 429:
            err_msg = api_data.get("error_message") if isinstance(api_data, dict) else "Rate limited"
            print(err_msg)
            print(f"[!] CleanTalk IP->Geolocation Rate Limited Exceeded. Please wait 60 seconds or set COUNTRY=False. {response.status_code}")
        else:
            print(f"[!] Error: Unable to retrieve data for IP {ip}. Status code: {response.status_code}")
    except requests.RequestException as e:
        print(f"[!] Request failed: {e}")

    return data_list

# Takes a dataframe with the IP addresses, converts each IP address to country geolocation code.
def ip_to_country_code(dataframe):

    data = []

    if dataframe is None or dataframe.empty or 'ip_address' not in dataframe.columns:
        return pd.DataFrame(columns=["IP Address", "Country_Code"]) 

    unique_ips = dataframe['ip_address'].dropna().unique().tolist()
    for ip in unique_ips:
        try:
            get_country = get_country_code(ip)
            if get_country and isinstance(get_country, list) and len(get_country) > 0:
                parse_get_country = get_country[0].get("Country_Code", "UNK")
            else:
                parse_get_country = "UNK"
            data.append({"IP Address": ip, "Country_Code": parse_get_country})
        except Exception:
            data.append({"IP Address": ip, "Country_Code": "UNK"})
    
    df = pd.DataFrame(data)
    return df