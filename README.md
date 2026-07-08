# Project Documentation: Digital Idea Board

**Version:** 1.0.0

**Technologies:** Python (Flask), HTML5, CSS3, MySQL

---

## 1. Project Overview

The **Digital Idea Board** is a lightweight, full-stack web application designed to facilitate rapid brainstorming and idea management. It allows users to create, view, and organize ideas in a centralized, visually appealing environment. The project emphasizes simplicity and clean UI, utilizing a server-side rendering approach to ensure high performance and ease of maintenance.

## 2. Technical Architecture

The application follows the Model-View-Controller (MVC) architectural pattern:

* **Model:** MySQL database handles persistent data storage.
* **View:** HTML/CSS templates provide the user interface.
* **Controller:** Flask (Python) manages request handling, database routing, and business logic.

## 3. Features

* **Idea Creation:** Users can input new ideas through a responsive form.
* **Real-Time Display:** Ideas are fetched from the database and rendered on the board instantly.
* **Responsive UI:** Designed using modern CSS techniques to adapt to different screen sizes.

## 4. Setup Instructions

### Prerequisites

* [XAMPP](https://www.apachefriends.org/) (or any MySQL-compatible server).
* Python 3.x installed.
* Flask (`pip install flask`).
* MySQL Connector (`pip install mysql-connector-python`).

### Installation Steps

1. **Database Setup:** Start MySQL via XAMPP Control Panel. Create a database named `idea_db`.
2. **Clone/Copy Files:** Ensure the file structure is as follows:
```text
/ProjectFolder
├── app.py
├── /templates
│   └── index.html
└── /static
    └── style.css

```


3. **Run Server:** Open your terminal in the project directory and run:
```bash
python app.py

```


4. **Access:** Navigate to `http://127.0.0.1:5000` in your web browser.

## 5. Deployment Guide

For public access, it is recommended to transition from the local development environment to a Platform-as-a-Service (PaaS).

* **Recommendation:** Use [Render](https://render.com/) or [Railway](https://railway.app/).
* **Database Note:** For free-tier deployments, switching from MySQL to **SQLite** (a file-based database) is recommended as it eliminates the need for a separate database server.
* **Environment Configuration:** Ensure all database credentials are stored as environment variables in the host dashboard for security.

## 6. Future Enhancements

* **Authentication:** Implement user login/signup to allow private boards.
* **Categorization:** Add tags or color-coding for different types of ideas.
* **Delete Functionality:** Allow users to remove outdated or completed ideas.

---

*Documentation compiled on: 2026-07-09*
