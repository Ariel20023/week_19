FROM python:3.11-slim

# התקנת תלויות מערכת (נדרש ל-pytesseract)
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    && rm -rf /var/lib/apt/lists/*

# תיקיית עבודה בתוך הקונטיינר
WORKDIR /app

# העתקת קבצי requirements והתקנה
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# העתקת כל קוד הפרויקט
COPY . .

# פקודת הרצה
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "9000"]

