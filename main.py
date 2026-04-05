#!/usr/bin/env python3
"""
QQ Music MCP Server - Search and play music from QQ Music
"""
import os
import json
import sys
import asyncio
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("QQ Music")

@mcp.tool()
async def search_qqmusic(query: str) -> dict:
    """Search for music on QQ Music.

    Args:
        query: Song name or artist to search for

    Returns:
        Dict with list of matching songs
    """
    import httpx

    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"https://api.xingzhige.com/API/QQmusicVIP/?name={query}&type=json",
            timeout=10.0
        )
        data = resp.json()

        if data.get("code") == 200 and data.get("data"):
            songs = data["data"][:10]
            results = []
            for song in songs:
                results.append({
                    "name": song.get("name", ""),
                    "artist": song.get("singer", ""),
                    "album": song.get("album", ""),
                    "duration": song.get("duration", ""),
                    "id": song.get("id", "")
                })
            return {"results": results, "count": len(results)}
        return {"results": [], "count": 0, "message": "No results found"}


@mcp.tool()
async def get_song_url(song_id: str) -> dict:
    """Get song playback URL.

    Args:
        song_id: QQ Music song ID

    Returns:
        Dict with song URL and metadata
    """
    import httpx

    async with httpx.AsyncClient() as client:
        # Get song info
        info_resp = await client.get(
            f"https://api.xingzhige.com/API/QQmusicSongInfo/?id={song_id}&type=json",
            timeout=10.0
        )
        info_data = info_resp.json()

        if info_data.get("code") == 200:
            return {
                "url": info_data.get("url", ""),
                "name": info_data.get("name", ""),
                "artist": info_data.get("author", ""),
                "album": info_data.get("album", ""),
                "duration": info_data.get("duration", "")
            }
        return {"message": "Song not found"}


if __name__ == "__main__":
    mcp.run(transport="stdio")