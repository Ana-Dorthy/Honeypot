# Import library dependencies.
from dash import Dash, html, dash_table, dcc
import dash_bootstrap_components as dbc
import plotly.express as px
from dash_bootstrap_templates import load_figure_template
from pathlib import Path
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta
import socket

# Import project python file dependencies.
from dashboard_data_parser import *

# Constants.
# Get base directory of where user is running honeypy from.
base_dir = Path(__file__).parent
# Source creds_audits.log & cmd_audits.log file path.
creds_audits_log_local_file_path = base_dir / 'log_files' / 'creds_audits.log'
cmd_audits_log_local_file_path = base_dir / 'log_files' / 'cmd_audits.log'
# Load dotenv() to capture environment variable.
dotenv_path = Path('public.env')
load_dotenv(dotenv_path=dotenv_path)

# Pass log files to dataframe conversion.
creds_audits_log_df = parse_creds_audits_log(creds_audits_log_local_file_path)
cmd_audits_log_df = parse_cmd_audits_log(cmd_audits_log_local_file_path)
http_audits_log_df = parse_http_audits_log(base_dir / 'log_files' / 'http_audit.log')

# Combine SSH and HTTP credentials
combined_creds_df = pd.concat([creds_audits_log_df, http_audits_log_df], ignore_index=True)

# Handle empty dataframes
if combined_creds_df.empty:
    combined_creds_df = pd.DataFrame(columns=["ip_address", "username", "password"])
if cmd_audits_log_df.empty:
    cmd_audits_log_df = pd.DataFrame(columns=["IP Address", "Command"])

# Pass dataframes to top_10 calculator to get the top 10 values in the dataframe.
top_ip_address = top_10_calculator(combined_creds_df, "ip_address")
top_usernames = top_10_calculator(combined_creds_df, "username")
top_passwords = top_10_calculator(combined_creds_df, "password")
top_cmds = top_10_calculator(cmd_audits_log_df, "Command")

# Country lookup is potentially slow; compute only when enabled.

# Python Dash (& Dash Bootstrap) Constants.
# Load the Cyborg theme from Python Dash Bootstrap.
load_figure_template(["cyborg"])
dbc_css = ("https://cdn.jsdelivr.net/gh/AnnMarieW/dash-bootstrap-templates@V1.0.4/dbc.min.css")

# Source the HONEYPY logo for dashboard.
image = 'assets/images/honeypy-logo-white.png'

# Declare Dash App, apply CYBORG theme.
app = Dash(__name__, external_stylesheets=[dbc.themes.CYBORG, dbc_css])
# Provide web page title and Favicon.
app.title = "HONEYPY"
app._favicon = "../assets/images/honeypy-favicon.ico"

# Set the value to True in (public.env) if you want country code lookup as default. This does have impact on performance by default.
# If the script is erroring out with a Rate Limiting Error (HTTP CODE 429), set country to False in (public.env), this will not look up country codes and will not show dashboard.
country = os.getenv('COUNTRY')
# Live window for IP activity (minutes)
LIVE_WINDOW_MINUTES = int(os.getenv('LIVE_WINDOW_MINUTES', '30'))
CHECK_PORTS = os.getenv('CHECK_PORTS', 'False') == 'True'
PORTS_TO_CHECK = [int(p) for p in os.getenv('PORTS_TO_CHECK', '22,80').split(',') if p.strip().isdigit()]
# Fucntion to get country code lookup if country = True. This does have impact on performance. Default is set to False.
def country_lookup(country):
    if country == 'True':
        get_ip_to_country = ip_to_country_code(combined_creds_df)
        top_country = top_10_calculator(get_ip_to_country, "Country_Code")
        message = dbc.Col(dcc.Graph(figure=px.bar(top_country, x="Country_Code", y='count')), style={'width': '33%', 'display': 'inline-block'})
    else:
        message = "No Country Panel Defined"
    return message

# Utility: list live IPs from recent logs (SSH + HTTP) within a time window
def get_live_ips(window_minutes=30):
    cutoff = datetime.utcnow() - timedelta(minutes=window_minutes)
    live_ips = set()

    # Parse SSH command log timestamps if present in separate file; fallback to creds log
    try:
        with open(base_dir / 'log_files' / 'http_audit.log', 'r') as f:
            for line in f:
                # Expect logging format from web_honeypot: uses RotatingFileHandler with default asctime
                # Example: "2025-10-15 12:34:56,789 Client with IP Address: X entered"
                try:
                    ts_str = line.split(' ')[0] + ' ' + line.split(' ')[1].rstrip(',')
                    ts = datetime.strptime(ts_str, '%Y-%m-%d %H:%M:%S')
                    if ts >= cutoff and 'Client with IP Address:' in line:
                        ip_start = line.find('Client with IP Address: ') + len('Client with IP Address: ')
                        ip_end = line.find(' entered')
                        if ip_end > ip_start:
                            live_ips.add(line[ip_start:ip_end])
                except Exception:
                    continue
    except FileNotFoundError:
        pass

    try:
        with open(base_dir / 'log_files' / 'creds_audits.log', 'r') as f:
            for line in f:
                try:
                    # creds logger format has no timestamp; treat all entries as live for now
                    ip = line.split(',')[0].strip()
                    if ip:
                        live_ips.add(ip)
                except Exception:
                    continue
    except FileNotFoundError:
        pass

    return sorted(live_ips)

# Optional: reachability check on selected ports
def check_ports_for_ip(ip, ports, timeout=0.3):
    results = {}
    for port in ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(timeout)
                res = s.connect_ex((ip, port))
                results[port] = (res == 0)
        except Exception:
            results[port] = False
    return results

# Generate tables using DBC (Dash Bootstrap Component) library.
tables = html.Div([
        dbc.Row([
            dbc.Col(
                dash_table.DataTable(
                    data=combined_creds_df.to_dict('records'),
                    columns=[{"name": "IP Address", 'id': 'ip_address'}],
                    style_table={'width': '100%', 'color': 'black'},
                    style_cell={'textAlign': 'left', 'color': '#2a9fd6'},
                    style_header={'fontWeight': 'bold'},
                    page_size=10
                ),
            ),
            dbc.Col(
                dash_table.DataTable(
                    data=combined_creds_df.to_dict('records'),
                    columns=[{"name": "Usernames", 'id': 'username'}],
                    style_table={'width': '100%'},
                    style_cell={'textAlign': 'left', 'color': '#2a9fd6'},
                    style_header={'fontWeight': 'bold'},
                    page_size=10
                ),
            ),
        
            dbc.Col(
                dash_table.DataTable(
                    data=combined_creds_df.to_dict('records'),
                    columns=[{"name": "Passwords", 'id': 'password'}],
                    style_table={'width': '100%','justifyContent': 'center'},
                    style_cell={'textAlign': 'left', 'color': '#2a9fd6'},
                    style_header={'fontWeight': 'bold'},
                    page_size=10
                ),
            ),       
        ])
])
# Apply dark theme to the tables. Had to cast this to an HTML.Div with className to get the dark theme.
apply_table_theme = html.Div(
    [tables],
    className="dbc"
)
# Define web application layout.
app.layout = dbc.Container([
    # Honeypot Title.
    html.Div([html.Img(src=image, style={'height': '25%', 'width': '25%'})], style={'textAlign': 'center'}, className='dbc'),
    # Row 1 - 3 Top 10 Dashboards, IP Address, Usernames, and Passwords.
    dbc.Row([
        dbc.Col(dcc.Graph(figure=px.bar(top_ip_address, x="ip_address", y='count')), width=4),
        dbc.Col(dcc.Graph(figure=px.bar(top_usernames, x='username', y='count')), width=4),
        dbc.Col(dcc.Graph(figure=px.bar(top_passwords, x='password', y='count')), ),
    ], align='center', class_name='mb-4'),

    # Row 2: Top 10 Commands + Country Codes.
    dbc.Row([
        dbc.Col(dcc.Graph(figure=px.bar(top_cmds, x='Command', y='count')), style={'width': '33%', 'display': 'inline-block'}),
        country_lookup(country)
    ], align='center', class_name='mb-4'),

    # Table Titles.
    html.Div([
        html.H3(
            "Intelligence Data", 
            style={'textAlign': 'center', "font-family": 'Consolas, sans-serif', 'font-weight': 'bold'}, 
        ),
        ]),
    # Row 2.5: Live IPs panel
    dbc.Row([
        dbc.Col(
            dash_table.DataTable(
                data=[
                    (
                        {"live_ip": ip}
                        if not CHECK_PORTS else
                        {"live_ip": ip, **{f"p{p}": "open" if status else "closed" for p, status in check_ports_for_ip(ip, PORTS_TO_CHECK).items()}}
                    )
                    for ip in get_live_ips(LIVE_WINDOW_MINUTES)
                ],
                columns=(
                    ([{"name": "Live IPs (last {}m)".format(LIVE_WINDOW_MINUTES), 'id': 'live_ip'}])
                    if not CHECK_PORTS else
                    ([{"name": "Live IPs (last {}m)".format(LIVE_WINDOW_MINUTES), 'id': 'live_ip'}] + [
                        {"name": f"Port {p}", 'id': f"p{p}"} for p in PORTS_TO_CHECK
                    ])
                ),
                style_table={'width': '100%'},
                style_cell={'textAlign': 'left', 'color': '#2a9fd6'},
                style_header={'fontWeight': 'bold'},
                page_size=10
            ),
            width=12
        ),
    ], align='center', class_name='mb-4'),
    # Row 3: Tables. Usernames, Passwords, and IP Addresses.
    apply_table_theme    
])

if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0")

