# QQ Music MCP Server

MCP (Model Context Protocol) server for searching and playing music from QQ Music.

## Features

- Search songs from QQ Music database
- Get song metadata (name, artist, album)
- Integration with Xiaozhi AI assistant

## Tools

### search_qqmusic
Search for music on QQ Music.

**Parameters:**
| Name | Type | Description |
|------|------|-------------|
| query | string | Song name or artist to search for |

### get_song_info
Get detailed information about a song.

**Parameters:**
| Name | Type | Description |
|------|------|-------------|
| song_id | string | QQ Music song ID |

## imcp.pro Configuration

### npx Command (stdio mode)
```
npx qqmusic-mcp-server
```

### Environment Variables
(None required - uses free API)

### Required Packages
```
@modelcontextprotocol/sdk
axios
express
```

## Installation

```bash
# Clone repository
git clone https://github.com/ErwinGluttony/qqmusic-mcp-server.git
cd qqmusic-mcp-server

# Install dependencies
npm install

# Build
npm run tsc
```

## Usage

### Run with stdio (for MCP)
```bash
npm run start
```

## API

Uses free QQ Music API from xingzhige.com

## License

MIT License