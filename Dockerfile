# Python muhitini tanlaymiz
FROM python:3.13

# Ishchi katalogni belgilaymiz
WORKDIR /app

# Kutubxonalar o'rnatish uchun faylni nusxalaymiz
COPY requirements.txt .

# Kutubxonalarni o'rnatamiz
RUN pip install --no-cache-dir -r requirements.txt

# Loyihaning barcha kodlarini konteyner ichiga ko'chiramiz
COPY . .

# FastAPI'ni ishga tushiramiz (odatda 8000 portda)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]