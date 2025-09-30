from mcp.server.fastmcp import FastMCP  

mcp = FastMCP("weather")    

@mcp.tool()
def get_weather(city: str) -> str:
    """Get the current weather for a given city.

    Args:
        city (str): The name of the city to get the weather for.    

    Returns:
        str: A string describing the current weather in the city.
    """
    # In a real implementation, this function would call a weather API.
    # Here, we'll just return a mock response.
    return f"The current weather in {city} is sunny with a temperature of 25°C."


if __name__ == "__main__":
    mcp.run(transport='streamable-http')