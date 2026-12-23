# 💜 SpendSmart – Personal Expense Tracker

A simple and modern Personal Expense Tracker built using **Python Flask** and **Docker**. SpendSmart helps users manage daily expenses through a clean and responsive dashboard.

## ✨ Features

- Add new expenses
- Delete expenses
- Calculate total spending automatically
- View total number of transactions
- Choose expense categories
- Modern purple dashboard design
- Responsive layout for mobile and desktop
- Docker container support

## 🛠️ Technologies Used

- Python
- Flask
- HTML
- CSS
- Docker
- Git & GitHub

## 📁 Project Structure

```text
expense-tracker/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## 🚀 Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/jacklinprincy14/expense-tracker.git
```

**2. Open the project folder**

```bash
cd expense-tracker
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python app.py
```

**5. Open in your browser**

```text
http://localhost:5000
```

## 🐳 Run Using Docker

**Build Docker image**

```bash
docker build -t expense-tracker:v3 .
```

**Run Docker container**

```bash
docker run -d --name expense-app -p 5000:5000 expense-tracker:v3
```

**Check running containers**

```bash
docker ps
```

Open `http://localhost:5000` in your browser.

## 📌 Note

This project currently stores expenses in application memory. Expenses will reset when the application restarts.

## 👩‍💻 Author

**Jacklin Princy**

GitHub: [jacklinprincy14](https://github.com/jacklinprincy14)

---

⭐ If you like this project, consider giving it a star!
