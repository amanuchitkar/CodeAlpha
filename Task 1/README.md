# URL Shortener - Flask Application

A simple and elegant URL shortener built with Flask and SQLite.

## Features

- 🔗 Shorten long URLs instantly
- 📊 Track click statistics for each shortened URL
- 🎨 Beautiful and responsive frontend interface
- 💾 SQLite database for persistent storage
- 🔄 API endpoints for programmatic access
- 📋 One-click copy to clipboard
- 📈 View recent URLs and their statistics

## Project Structure

```
Task 1/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore file
├── README.md             # This file
├── templates/
│   └── index.html        # Frontend HTML
├── static/
│   ├── css/
│   │   └── style.css     # Styling
│   └── js/
│       └── script.js     # Frontend JavaScript
└── instance/
    └── urls.db           # SQLite database (created automatically)
```

## Setup Instructions (Windows)

### 1. Create Virtual Environment

```powershell
python -m venv venv
```

### 2. Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Run the Application

```powershell
python app.py
```

The application will start on `http://127.0.0.1:5000`

### 5. Access the Application

Open your web browser and go to:
```
http://127.0.0.1:5000
```

## API Endpoints

### 1. Shorten URL
- **Endpoint:** `POST /api/shorten`
- **Body:** `{"url": "https://example.com/very/long/url"}`
- **Response:**
```json
{
    "original_url": "https://example.com/very/long/url",
    "short_code": "abc123",
    "short_url": "http://127.0.0.1:5000/abc123",
    "message": "URL shortened successfully"
}
```

### 2. Redirect to Original URL
- **Endpoint:** `GET /<short_code>`
- **Response:** Redirects to the original URL

### 3. Get URL Statistics
- **Endpoint:** `GET /api/stats/<short_code>`
- **Response:**
```json
{
    "short_code": "abc123",
    "original_url": "https://example.com",
    "clicks": 42,
    "created_at": "2025-10-19T12:00:00"
}
```

### 4. Get All URLs
- **Endpoint:** `GET /api/urls`
- **Response:** Array of all shortened URLs with statistics

## Technologies Used

- **Backend:** Flask (Python)
- **Database:** SQLite with Flask-SQLAlchemy
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Styling:** Custom CSS with gradient design

## Features Implemented

✅ Flask backend server
✅ API endpoint to shorten URLs
✅ Unique short code generation
✅ SQLite database for URL mapping
✅ Redirect route for short URLs
✅ Click tracking
✅ Beautiful frontend interface
✅ Copy to clipboard functionality
✅ Recent URLs display
✅ Responsive design

## Database Schema

**URL Model:**
- `id` (Integer, Primary Key)
- `original_url` (String, max 2048 chars)
- `short_code` (String, max 10 chars, unique)
- `created_at` (DateTime)
- `clicks` (Integer, default 0)

## Usage Examples

### Using the Web Interface
1. Open the application in your browser
2. Enter a long URL in the input field
3. Click "Shorten" button
4. Copy the generated short URL
5. Share it anywhere!

### Using cURL (Command Line)

```powershell
curl -X POST http://127.0.0.1:5000/api/shorten -H "Content-Type: application/json" -d "{\"url\":\"https://example.com\"}"
```

## Future Enhancements

- Custom short codes
- QR code generation
- URL expiration dates
- User authentication
- Advanced analytics
- API rate limiting

## Author

Created for CodeAlpha Internship - Task 1

## License

This project is open source and available for educational purposes.
