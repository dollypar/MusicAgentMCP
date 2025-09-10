# from mcp.server.fastmcp import FastMCP
# from googleapiclient.discovery import build
# import os

# app = FastMCP("social-trend-server")

# youtube = build("youtube", "v3", developerKey=os.getenv("YOUTUBE_API_KEY"))

# @app.tool()
# def get_trending_music(region: str = "US") -> list[dict]:
#     """Fetch trending music videos from YouTube for a given region."""
#     request = youtube.videos().list(
#         part="snippet,statistics",
#         chart="mostPopular",
#         regionCode=region,
#         videoCategoryId="10",  # Music category
#         maxResults=10
#     )
#     response = request.execute()
#     return [
#         {"title": item["snippet"]["title"], "channel": item["snippet"]["channelTitle"]}
#         for item in response["items"]
#     ]
