# GitHub Webhook Listener 

This project demonstrates a GitHub webhook integration that captures repository activities such as **Push**, **Pull Request**, and **Merge** events, stores them in **MongoDB**, and displays them in real-time on a **React UI** that polls data every 15 seconds.

---

##  Features

- GitHub Webhook integration using Flask
- Handles following GitHub events:
  - Push
  - Pull Request
  - Merge (Bonus)
- Stores structured event data in MongoDB
- React frontend polls backend every 15 seconds
- Displays repository activity in human-readable format
- Uses ngrok for exposing local webhook endpoint

---

## 🛠 Tech Stack

### Backend
- Python
- Flask
- Flask-CORS
- MongoDB (PyMongo)
- ngrok

### Frontend
- React.js
- JavaScript (ES6)
- Fetch API

---

##  Webhook Events Format

### EXAMPLE :
### UI
<img width="1358" height="725" alt="Screenshot 2026-01-29 162242" src="https://github.com/user-attachments/assets/78ba4629-3b84-490f-86d7-e2a58ddcbe73" />

### MongoDB collection:
<img width="1305" height="488" alt="image" src="https://github.com/user-attachments/assets/0f5c9e50-1269-458f-9d01-59b958d9ddf3" />

---

##  Architecture Flow

```
GitHub Repository
↓
GitHub Webhook
↓
Flask Backend (ngrok exposed)
↓
MongoDB (events collection)
↓
React UI (polls every 15 seconds)

```


##  Setup Instructions

### Backend
```
pip install flask flask-cors pymongo
python app.py
```

### Expose webhook using ngrok:
```
ngrok http 5000
```
### Frontend :
```
cd frontend
npm install
npm start
```

## Testing :
- Push: Push a commit to any branch

- Pull Request: Create a PR from feature branch to main

- Merge: Merge the PR into main branch

##  Author

Pradeep S. Borude
- BCA Student | Full-Stack Developer
- GitHub: https://github.com/Pradeep-Borude
- Portfolio: https://pradeepsportfolio.vercel.app/

