# QQ Music MCP Server

MCP server for searching and playing music from QQ Music.

## Tools

### search_qqmusic
Search for music on QQ Music.

**Parameters:**
- `query` (str): Song name or artist to search for

**Returns:** List of matching songs with name, artist, album, duration

### get_song_url
Get song playback URL.

**Parameters:**
- `song_id` (str): QQ Music song ID

**Returns:** Song URL and metadata

## Setup

```bash
# Install dependencies
pip install mcp httpx

# Run
python main.py
```

## Usage with Xiaozhi

1. Deploy to imcp.pro
2. Get the WebSocket URL
3. Add to Xiaozhi MCP configuration