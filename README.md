# 🔗 URL Shortener

A clean, fast, and responsive web application built with **Flask (Python)** and **SQLite**. It allows users to convert long, cumbersome URLs into short, shareable links, tracks the total click count for each link, and displays a history dashboard of all created links.

---

## ✨ Features

- **Short URL Generation**: Converts long web addresses into 6-character short codes.
- **📊 Real-time Click Counter**: Tracks and displays how many times each shortened link has been visited.
- **📋 Links History Dashboard**: Displays a table of all generated URLs along with their creation date and click metrics.
- **✅ Automatic Link Validation**: Formats and validates input URLs (automatically prepends `https://` if omitted).
- **🎨 Modern Responsive UI**: Styled with Bootstrap 5 for a clean desktop and mobile experience.

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask, Flask-SQLAlchemy
- **Database**: SQLite
- **Frontend**: HTML5, Bootstrap 5 (CSS)

---

## 🚀 Getting Started

Follow these steps to run the application locally on your machine:

### 1. Clone the Repository
```bash
git clone https://github.com/vanshikamehtaaa/URL-Shortener.git
cd URL-Shortener
```

### 2. Create and Activate Virtual Environment
```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Flask Application
```bash
python app.py
```

### 5. Access the Web App
Open your web browser and navigate to:
```text
http://localhost:5001
```

---

## 📁 Project Structure

```text
URL-Shortener/
├── app.py              # Main Flask application logic & routes
├── instance/
│   └── url.db          # SQLite database
├── templates/
│   └── index.html      # HTML UI template
├── requirements.txt    # Python package dependencies
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
