# SPI CPI Calculator Website

A Flask-based web application to calculate:

- Semester Performance Index (SPI)
- Cumulative Performance Index (CPI)
- Required grades for target SPI

---

# Features

✅ Dynamic course entry  
✅ SPI calculation  
✅ CPI calculation  
✅ Grade prediction system  
✅ Based on university grading schema  
✅ Responsive UI  

---

# Grading Schema

| Grade | Points |
|------|------|
| O | 10 |
| A | 10 |
| B+ | 9 |
| B | 8 |
| C+ | 7 |
| C | 6 |
| D+ | 5 |
| D | 4 |
| F | 0 |

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <your_repo_link>
cd spi-cpi-calculator
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run Flask App

```bash
python app.py
```

---

## 5. Open Browser

```txt
http://127.0.0.1:5000
```

---

# Future Improvements

- Authentication
- Student login
- Semester-wise analytics
- Graphs and statistics
- GPA trend prediction
- Export PDF report
- Mobile responsive dashboard
- Dark mode