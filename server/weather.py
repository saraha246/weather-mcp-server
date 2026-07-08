#creating the server along with services which is gonna give us weather updates
#uv venv- to create an environment
#.venv\Scripts\activate - activate environment
#add libraries "mcp[cli]"- we want to use that sdk so

#mcp server is running, and all services are gonna be here


from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP 

#initialize the FastMCP server
mcp = FastMCP("weather")

#constants (here we're using website/api, we can also provide db key and stuff for connecting that)
NWS_API_BASE = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0" #this agent we need to use

#based on user agent and sm accept token, we'll be able to access api weather
#so i need to use https

#create a request based on the above 2 things we have

#first api call
async def make_nws_request(url: str) -> dict[str, Any] | None:
    """Make a request to the NWS API with proper error handling."""
    headers = {
        "User-Agent": USER_AGENT, #identifies the app to API
        "Accept": "application/geo+json" #tells the api i want GeoJSON data/response
    }
    async with httpx.AsyncClient() as client: #opens async http client
        try:
            response = await client.get(url, headers=headers, timeout=30.0) #get request with 30 sec timeout
            response.raise_for_status() #checks if response is successful, if not raises an error
            return response.json() #parses as json
        except Exception:
            return None

def format_alert(feature: dict) -> str:
    """Format an alert feature into a readable string."""
    props = feature["properties"]
    return f"""
        Event: {props.get('event', 'Unknown')}
        Area: {props.get('areaDesc', 'Unknown')}
        Severity: {props.get('severity', 'Unknown')}
        Description: {props.get('description', 'No description available')}
        Instructions: {props.get('instruction', 'No specific instructions provided')}
        """
#implement services 
@mcp.tool() #decorator
#tool/service- get_alerts
async def get_alerts(state: str) -> str:
    #below in quotes is my d oc string, helps  llm to understand 
    """Get weather alerts for a US state.

    Args:
        state: Two-letter US state code (e.g. CA, NY)
    """
    url = f"{NWS_API_BASE}/alerts/active/area/{state}"
    data = await make_nws_request(url)

    if not data or "features" not in data:
        return "Unable to fetch alerts or no alerts found."

    if not data["features"]:
        return "No active alerts for this state."

    alerts = [format_alert(feature) for feature in data["features"]]
    return "\n---\n".join(alerts)

#run in mcp inspector, ide, terminal, streamlit, fastapi, etc
#mcp inspector- transport type stdio- local, sse- server-sent events- client to server connection

#resource- get end points

@mcp.resource("echo://{message}")
def echo_resource(message: str) -> str:
    """Echo a message as a resource"""
    return f"Resource echo: {message}"

