from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)
# Memberikan izin akses dari mana saja secara eksplisit
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Konfigurasi Database PostgreSQL
# Pastikan DB_PASS diisi dengan password yang kamu buat saat instalasi PostgreSQL
DB_HOST = "localhost"
DB_NAME = "event_kampus"
DB_USER = "postgres"
DB_PASS = "admin123" 
DB_PORT = "5432"

def get_db_connection():
    # Fungsi untuk membuka koneksi ke database
    return psycopg2.connect(
        host=DB_HOST, 
        database=DB_NAME, 
        user=DB_USER, 
        password=DB_PASS, 
        port=DB_PORT
    )

@app.route('/api/events', methods=['GET'])
def get_events():
    # Mengambil daftar semua event
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor) 
    cur.execute('SELECT * FROM events ORDER BY id DESC;')
    events = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(events), 200

@app.route('/api/events', methods=['POST'])
def add_event():
    # Menambah event baru melalui form
    data = request.json
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        'INSERT INTO events (nama, tanggal, lokasi) VALUES (%s, %s, %s) RETURNING *;',
        (data['nama'], data['tanggal'], data['lokasi'])
    )
    new_event = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return jsonify(new_event), 201

if __name__ == '__main__':
    # Menjalankan server di port 3000
    app.run(host='0.0.0.0', port=3000, debug=True)