# Authentication & Database Setup

## Overview
Added SQLite database and basic authentication for single-user management.

## Features
- SQLite database with user and projects tables
- Basic authentication with username/password
- Token-based session management
- Password hashing with SHA256

## API Endpoints

### Authentication

#### Register User
```
POST /register
Content-Type: application/json

{
  "username": "admin",
  "password": "yourpassword"
}
```

Response:
```json
{
  "success": true,
  "message": "User registered successfully"
}
```

#### Login
```
POST /login
Content-Type: application/json

{
  "username": "admin",
  "password": "yourpassword"
}
```

Response:
```json
{
  "success": true,
  "token": "generated_token_here",
  "username": "admin"
}
```

### Protected Endpoints
The following endpoints now require authentication (send token in Authorization header):

- `POST /chat` - Chat with AI (requires: `Authorization: Bearer <token>`)
- `POST /save-project` - Save project (requires: `Authorization: Bearer <token>`)

### Public Endpoints
- `POST /template` - Get template (no auth required)
- `POST /register` - Register user
- `POST /login` - Login user

## Database Schema

### User Table
- `id`: Primary key
- `username`: Unique username
- `password`: Hashed password (SHA256)
- `created_at`: Timestamp

### Projects Table
- `id`: Primary key
- `user_id`: Foreign key to user
- `project_name`: Name of the project
- `project_path`: File system path
- `created_at`: Timestamp

## Usage Example

1. Register a user:
```bash
curl -X POST http://localhost:3000/register \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

2. Login to get token:
```bash
curl -X POST http://localhost:3000/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

3. Use token for protected endpoints:
```bash
curl -X POST http://localhost:3000/chat \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{"messages": [{"role": "user", "content": "Hello"}]}'
```

## Notes
- This is a basic single-user authentication system
- Token is stored in-memory (resets on server restart)
- Database file is created as `app.db` in the project root
- Only one user can be logged in at a time (single token)
