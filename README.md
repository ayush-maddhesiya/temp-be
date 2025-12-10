# Backend - Python FastAPI Application

## Overview
FastAPI backend for AI-powered website builder with authentication and database storage.

## Tech Stack
- **Framework**: FastAPI
- **Database**: SQLite
- **AI**: Google Gemini (via langchain-google-genai)
- **Authentication**: Token-based (Bearer tokens)
- **Password Hashing**: SHA256

## Project Structure
```
be-python/
├── app/
│   ├── __init__.py
│   ├── main.py              # Main FastAPI application
│   ├── database.py          # SQLite database operations
│   ├── auth.py              # Authentication logic
│   ├── prompts.py           # AI prompts
│   ├── utils.py             # Utility functions
│   └── defaults/            # Default templates
│       ├── __init__.py
│       ├── node.py
│       └── react.py
├── projects/                # Saved projects directory
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables
├── app.db                   # SQLite database (auto-created)
└── README.md               # This file
```

## Features

### 🔐 Authentication System
- User registration with hashed passwords (SHA256)
- Token-based authentication
- Single-user session management
- Protected API routes

### 💾 Database Storage
- SQLite database with two tables:
  - **users**: Store user credentials
  - **projects**: Store project metadata (linked to users)
- Auto-initialization on first run
- Foreign key relationships

### 🤖 AI Integration
- Google Gemini 2.0 Flash for code generation
- Template detection (Node.js vs React)
- Conversational AI for iterative development
- Step-by-step code generation

### 📁 Project Management
- Save generated projects to filesystem
- Store project metadata in database
- Export functionality
- User-specific project tracking

## Installation

### Prerequisites
- Python 3.8+
- Google API Key (for Gemini)

### Setup Steps

1. **Clone the repository** (if not already done)
   ```bash
   cd codex/be-python
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file:
   ```bash
   GOOGLE_API_KEY=your_google_api_key_here
   ```

5. **Run the application**
   ```bash
   python3 app/main.py
   ```

   The server will start on `http://localhost:3000`

## API Endpoints

### Public Endpoints (No Authentication Required)

#### 1. Register User
```http
POST /register
Content-Type: application/json

{
  "username": "your_username",
  "password": "your_password"
}
```

**Response:**
```json
{
  "success": true,
  "message": "User registered successfully"
}
```

#### 2. Login
```http
POST /login
Content-Type: application/json

{
  "username": "your_username",
  "password": "your_password"
}
```

**Response:**
```json
{
  "success": true,
  "token": "generated_token_here",
  "username": "your_username"
}
```

#### 3. Get Template
```http
POST /template
Content-Type: application/json

{
  "prompt": "Create a React portfolio website"
}
```

**Response:**
```json
{
  "prompts": ["...system prompts..."],
  "uiPrompts": ["...UI prompts..."]
}
```

### Protected Endpoints (Require Authentication)

**All protected endpoints require the Authorization header:**
```
Authorization: Bearer your_token_here
```

#### 4. Chat with AI
```http
POST /chat
Content-Type: application/json
Authorization: Bearer your_token_here

{
  "messages": [
    {"role": "user", "content": "Create a homepage"},
    {"role": "assistant", "content": "...previous response..."},
    {"role": "user", "content": "Add a contact form"}
  ]
}
```

**Response:**
```json
{
  "response": "<boltArtifact>...generated code...</boltArtifact>"
}
```

#### 5. Save Project
```http
POST /save-project
Content-Type: application/json
Authorization: Bearer your_token_here

{
  "projectName": "My Portfolio",
  "files": [
    {
      "name": "index.html",
      "type": "file",
      "content": "<!DOCTYPE html>...",
      "path": "/index.html"
    },
    {
      "name": "css",
      "type": "folder",
      "children": [...]
    }
  ]
}
```

**Response:**
```json
{
  "success": true,
  "message": "Project saved successfully",
  "path": "/path/to/saved/project"
}
```

## Database Schema

### Users Table
```sql
CREATE TABLE user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Projects Table
```sql
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    project_name TEXT NOT NULL,
    project_path TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES user (id)
);
```

## Authentication Flow

### Registration Flow
1. User sends username/password to `/register`
2. Backend hashes password with SHA256
3. Stores user in database
4. Returns success message

### Login Flow
1. User sends credentials to `/login`
2. Backend verifies password hash
3. Generates random 64-character token
4. Stores token in memory with user_id
5. Returns token to client

### Protected Request Flow
1. Client includes token in Authorization header
2. Backend validates token via `verify_token` dependency
3. Extracts user_id from token
4. Processes request with user context
5. Returns response or 401 if invalid

## Code Changes Made

### New Files Created

1. **`app/database.py`** - Database operations
   - `init_db()` - Initialize tables
   - `get_user(username)` - Fetch user by username
   - `create_user(username, password)` - Create new user
   - `save_project_metadata(user_id, name, path)` - Save project info

2. **`app/auth.py`** - Authentication logic
   - `hash_password(password)` - SHA256 hashing
   - `verify_password(plain, hashed)` - Verify password
   - `create_token()` - Generate random token
   - `authenticate_user(username, password)` - Login logic
   - `register_user(username, password)` - Registration logic
   - `verify_token(authorization)` - Token validation dependency

### Modified Files

1. **`app/main.py`**
   - Added imports for database and auth modules
   - Added `init_db()` call on startup
   - Added `/register` endpoint
   - Added `/login` endpoint
   - Modified `/chat` to require authentication
   - Modified `/save-project` to require authentication and save to DB

## Configuration

### Environment Variables
```bash
# Required
GOOGLE_API_KEY=your_google_api_key

# Optional (defaults shown)
# Database will be created as app.db in current directory
# Projects saved to ./projects/ directory
```

### Port Configuration
The application runs on port 3000 by default:
```python
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3000)
```

## Security Notes

### Current Implementation
- ✅ Password hashing with SHA256
- ✅ Token-based authentication
- ✅ Authorization header validation
- ✅ Single-user session management
- ✅ In-memory token storage

### Production Recommendations
- 🔄 Use bcrypt or argon2 instead of SHA256
- 🔄 Implement JWT tokens with expiration
- 🔄 Store tokens in database with TTL
- 🔄 Add rate limiting
- 🔄 Add HTTPS/TLS
- 🔄 Add CSRF protection
- 🔄 Add input validation/sanitization
- 🔄 Add refresh token mechanism

## Development

### Running in Development Mode
```bash
# With auto-reload
uvicorn app.main:app --reload --port 3000

# Or using the main script
python3 app/main.py
```

### Testing API Endpoints

1. **Register a user:**
```bash
curl -X POST http://localhost:3000/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"test123"}'
```

2. **Login:**
```bash
curl -X POST http://localhost:3000/login \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"test123"}'
```

3. **Test protected endpoint:**
```bash
TOKEN="your_token_from_login"
curl -X POST http://localhost:3000/chat \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"messages":[{"role":"user","content":"Hello"}]}'
```

### Viewing Database
```bash
# Install sqlite3 if not available
sqlite3 app.db

# List tables
.tables

# View users
SELECT * FROM user;

# View projects
SELECT * FROM projects;

# Exit
.exit
```

## Troubleshooting

### Database Issues
**Problem**: Database not created
- Check write permissions in current directory
- Verify `init_db()` is being called

**Problem**: Foreign key errors
- SQLite foreign keys are enabled by default in Python

### Authentication Issues
**Problem**: 401 Unauthorized errors
- Verify token is included in Authorization header
- Check token format: `Bearer <token>`
- Verify user is logged in and token matches

**Problem**: Cannot register user
- Username might already exist
- Check database permissions

### API Issues
**Problem**: CORS errors
- CORS is configured to allow all origins in development
- Check if backend is running

**Problem**: Connection refused
- Verify backend is running on port 3000
- Check if port is already in use

## Dependencies

### Main Dependencies
```
fastapi==0.123.0          # Web framework
uvicorn==0.38.0           # ASGI server
pydantic==2.12.5          # Data validation
python-dotenv==1.2.1      # Environment variables
langchain-google-genai    # Google AI integration
langchain-core            # LangChain core
langgraph                 # LangGraph for workflows
```

### Full Dependencies
See `requirements.txt` for complete list

## File Locations

### Generated Content
- **Database**: `./app.db` (SQLite file)
- **Projects**: `./projects/` directory
- **Project naming**: `{project_name}_{timestamp}/`

### Logs
Currently logs to console. For production, consider:
- File logging
- Log rotation
- Structured logging (JSON)

## Next Steps

### Potential Enhancements
- [ ] Add JWT tokens with expiration
- [ ] Add refresh token support
- [ ] Add multi-user support
- [ ] Add project listing endpoint
- [ ] Add project deletion
- [ ] Add user profile management
- [ ] Add password reset functionality
- [ ] Add email verification
- [ ] Add file upload support
- [ ] Add WebSocket support for real-time updates
- [ ] Add API documentation with OpenAPI/Swagger
- [ ] Add rate limiting
- [ ] Add request logging
- [ ] Add error tracking (Sentry)
- [ ] Add health check endpoint

## Support

For issues or questions:
1. Check the logs for error messages
2. Verify all environment variables are set
3. Ensure database is properly initialized
4. Check API endpoint documentation

## License

[Your License Here]

## Contributors

[Your Name/Team]

---

**Last Updated**: December 2024
**Version**: 1.0.0
