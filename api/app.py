import os
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

# cria conexão com banco
def get_connection():
  return psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
  )

@app.route("/")
def home():
  return jsonify({"message": "API + PostgreSQL Funcionando!"})

@app.route("/visitas")
def visitas():
  conn = get_connection()
  cur = conn.cursor()

  cur.execute("""
    CREATE TABLE IF NOT EXISTS visitas (
      id SERIAL PRIMARY KEY
    )
  """)

  cur.execute("INSERT INTO visitas DEFAULT VALUES")
  conn.commit()

  cur.execute("SELECT COUNT(*) FROM visitas")
  quantidade = cur.fetchone()[0]

  cur.close()
  conn.close()

  return jsonify({"visitas": quantidade})

if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)
