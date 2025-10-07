# app.py
from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_cors import CORS
import mysql.connector
import os, datetime
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

app = Flask(__name__)
app.secret_key = "sehatbugar_secret_2025"
CORS(app, supports_credentials=True)

# ====== CONFIG ======
ADMIN_LOGIN_CODE = os.getenv("ADMIN_LOGIN_CODE", "ADMIN-2025")

# ====== HELPERS ======
def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if session.get("role") != "admin":
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapper

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="retail_db"
    )

# ====== HEALTH ======
@app.get("/health")
def health():
    return {"service": "sehat_bugar_pos", "status": "ok"}

# ====== AUTH ======
@app.route("/", methods=["GET", "POST"])
def login():
    # redirect if already logged in
    if "role" in session:
        return redirect(url_for("admin_dashboard" if session["role"] == "admin" else "kasir_dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        role = request.form.get("role", "kasir")

        if not email or not password:
            return render_template("login.html", error="Email dan password wajib diisi!")

        db = get_db()
        cursor = db.cursor(dictionary=True)

        if role == "admin":
            admin_code = request.form.get("admin_code", "").strip()
            if admin_code != ADMIN_LOGIN_CODE:
                db.close()
                return render_template("login.html", error="Admin code salah!", last_email=email, last_role=role)

            cursor.execute(
                "SELECT admin_id AS id, email, username, password_hash, full_name FROM admin_users WHERE email=%s",
                (email,))
            user = cursor.fetchone()
            db.close()

            if user and check_password_hash(user["password_hash"], password):
                session["user_id"] = user["id"]
                session["role"] = "admin"
                session["username"] = user["username"]
                session["email"] = user["email"]
                return redirect(url_for("admin_dashboard"))
            else:
                return render_template("login.html", error="Email atau password salah!", last_email=email, last_role=role)

        # role kasir
        cursor.execute("SELECT kasir_id AS id, email, username, password_hash, full_name FROM kasir_users WHERE email=%s",
                       (email,))
        user = cursor.fetchone()
        db.close()

        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["role"] = "kasir"
            session["username"] = user["username"]
            session["email"] = user["email"]
            return redirect(url_for("kasir_dashboard"))
        else:
            return render_template("login.html", error="Email atau password salah!", last_email=email, last_role="kasir")

    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if "role" in session:
        return redirect(url_for("admin_dashboard" if session["role"] == "admin" else "kasir_dashboard"))

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        role = request.form.get("role", "kasir")

        if not username or not email or not password:
            return render_template("signup.html", error="Username, email, dan password wajib diisi.",
                                   prev={"full_name": full_name, "username": username, "email": email, "role": role})

        db = get_db()
        cursor = db.cursor(dictionary=True)

        try:
            if role == "admin":
                signup_admin_code = request.form.get("signup_admin_code", "").strip()
                if signup_admin_code != ADMIN_LOGIN_CODE:
                    db.close()
                    return render_template("signup.html", error="Admin code salah untuk pendaftaran admin.",
                                           prev={"full_name": full_name, "username": username, "email": email, "role": role})

                cursor.execute("SELECT 1 FROM admin_users WHERE email=%s OR username=%s", (email, username))
                if cursor.fetchone():
                    db.close()
                    return render_template("signup.html", error="Email atau username sudah dipakai.",
                                           prev={"full_name": full_name, "username": username, "email": email, "role": role})

                cursor.execute("""
                    INSERT INTO admin_users (email, username, password_hash, full_name, created_at)
                    VALUES (%s,%s,%s,%s,NOW())
                """, (email, username, generate_password_hash(password), full_name))
                db.commit()
                db.close()
                return redirect(url_for("login"))

            # role kasir
            cursor.execute("SELECT 1 FROM kasir_users WHERE email=%s OR username=%s", (email, username))
            if cursor.fetchone():
                db.close()
                return render_template("signup.html", error="Email atau username sudah dipakai.",
                                       prev={"full_name": full_name, "username": username, "email": email, "role": role})

            cursor.execute("""
                INSERT INTO kasir_users (email, username, password_hash, full_name, created_at)
                VALUES (%s,%s,%s,%s,NOW())
            """, (email, username, generate_password_hash(password), full_name))
            db.commit()
            db.close()
            return redirect(url_for("login"))

        except Exception as e:
            db.rollback()
            db.close()
            return render_template("signup.html", error=f"Terjadi kesalahan: {e}",
                                   prev={"full_name": full_name, "username": username, "email": email, "role": role})

    return render_template("signup.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ====== API PRODUK & POS ======
@app.get("/api/produk")
def get_produk():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT id_produk, nama_produk, harga_jual, quantity FROM produk WHERE quantity > 0 ORDER BY nama_produk")
    products = cursor.fetchall()
    db.close()
    return jsonify(products)

@app.post("/api/pos")
def create_pos():
    if session.get("role") != "kasir":
        return jsonify({"error": "Unauthorized"}), 401

    data = request.json or {}
    items = data.get("items", [])
    metode_bayar = data.get("metode_bayar", "cash")
    uang_dibayar = float(data.get("uang_dibayar", 0))

    if not items:
        return jsonify({"error": "Tidak ada produk yang dipilih"}), 400
    if metode_bayar not in ("cash", "debit", "qris"):
        return jsonify({"error": "Metode bayar tidak didukung"}), 400

    db = get_db()
    cursor = db.cursor(dictionary=True)

    try:
        total_transaksi = 0.0
        # validasi stok & hitung total
        for item in items:
            produk_id = item.get("id_produk")
            qty = int(item.get("qty", 1))
            cursor.execute("SELECT harga_jual, quantity, nama_produk FROM produk WHERE id_produk=%s", (produk_id,))
            produk = cursor.fetchone()
            if not produk:
                db.close()
                return jsonify({"error": f"Produk ID {produk_id} tidak ditemukan"}), 404
            if produk["quantity"] < qty:
                db.close()
                return jsonify({"error": f"Stok {produk['nama_produk']} tidak cukup. Tersedia: {produk['quantity']}"}), 400
            total_transaksi += float(produk["harga_jual"]) * qty

        if metode_bayar == "cash" and uang_dibayar < total_transaksi:
            db.close()
            return jsonify({"error": "Uang dibayar kurang"}), 400

        cursor.execute(
            "INSERT INTO transaksi (tanggal, total_harga, metode_bayar, kasir_id) VALUES (NOW(), %s, %s, %s)",
            (total_transaksi, metode_bayar, session.get("user_id"))
        )
        transaksi_id = cursor.lastrowid

        detail_items = []
        for item in items:
            produk_id = item.get("id_produk")
            qty = int(item.get("qty", 1))
            cursor.execute("SELECT harga_jual, nama_produk FROM produk WHERE id_produk=%s", (produk_id,))
            produk = cursor.fetchone()
            harga_satuan = float(produk["harga_jual"])
            subtotal = harga_satuan * qty

            cursor.execute("""INSERT INTO transaksi_detail
                                 (id_transaksi, id_produk, jumlah, harga_satuan, total_harga)
                               VALUES (%s,%s,%s,%s,%s)""",
                           (transaksi_id, produk_id, qty, harga_satuan, subtotal))

            cursor.execute("UPDATE produk SET quantity = quantity - %s WHERE id_produk=%s", (qty, produk_id))

            detail_items.append({
                "nama_produk": produk["nama_produk"],
                "qty": qty,
                "harga_satuan": harga_satuan,
                "subtotal": subtotal
            })

        db.commit()
        db.close()

        kembalian = uang_dibayar - total_transaksi if metode_bayar == "cash" else 0

        return jsonify({
            "message": "Transaksi berhasil",
            "id_transaksi": transaksi_id,
            "total": round(total_transaksi, 2),
            "uang_dibayar": uang_dibayar,
            "kembalian": round(kembalian, 2),
            "metode_bayar": metode_bayar,
            "items": detail_items,
            "tanggal": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }), 201

    except Exception as e:
        db.rollback()
        db.close()
        return jsonify({"error": str(e)}), 500

@app.get("/api/transaksi/<int:id_transaksi>")
def get_transaksi_detail(id_transaksi):
    if session.get("role") not in ("kasir", "admin"):
        return jsonify({"error": "Unauthorized"}), 401

    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT t.id_transaksi, t.tanggal, t.total_harga, t.metode_bayar, ku.username AS kasir
        FROM transaksi t
        LEFT JOIN kasir_users ku ON t.kasir_id = ku.kasir_id
        WHERE t.id_transaksi = %s
    """, (id_transaksi,))
    transaksi = cursor.fetchone()
    if not transaksi:
        db.close()
        return jsonify({"error": "Transaksi tidak ditemukan"}), 404

    cursor.execute("""
        SELECT td.id_detail AS id_transaksi_detail, td.id_produk, td.jumlah, td.harga_satuan, td.total_harga, p.nama_produk
        FROM transaksi_detail td
        JOIN produk p ON td.id_produk = p.id_produk
        WHERE td.id_transaksi = %s
    """, (id_transaksi,))
    details = cursor.fetchall()
    db.close()

    transaksi["details"] = details
    return jsonify(transaksi)

@app.get("/api/transaksi")
def get_all_transaksi():
    if session.get("role") not in ("kasir", "admin"):
        return jsonify({"error": "Unauthorized"}), 401

    limit = request.args.get('limit', 50, type=int)
    tanggal = request.args.get('tanggal')

    db = get_db()
    cursor = db.cursor(dictionary=True)

    query = "SELECT * FROM transaksi"
    params = []
    if tanggal:
        query += " WHERE DATE(tanggal) = %s"
        params.append(tanggal)
    query += " ORDER BY tanggal DESC LIMIT %s"
    params.append(limit)

    cursor.execute(query, tuple(params))
    rows = cursor.fetchall()
    db.close()
    return jsonify(rows)

@app.get("/api/laporan")
def get_laporan():
    if session.get("role") not in ("kasir", "admin"):
        return jsonify({"error": "Unauthorized"}), 401

    periode = request.args.get('periode', 'hari_ini')
    db = get_db()
    cursor = db.cursor(dictionary=True)

    if periode == 'hari_ini':
        date_filter = "DATE(t.tanggal) = CURDATE()"
    elif periode == 'minggu_ini':
        # ISO week (mode 1)
        date_filter = "YEARWEEK(t.tanggal, 1) = YEARWEEK(CURDATE(), 1)"
    elif periode == 'bulan_ini':
        date_filter = "YEAR(t.tanggal) = YEAR(CURDATE()) AND MONTH(t.tanggal) = MONTH(CURDATE())"
    else:
        date_filter = "1=1"

    cursor.execute(f"""
        SELECT COUNT(*) total_transaksi,
               COALESCE(SUM(total_harga),0) total_penjualan,
               COALESCE(AVG(total_harga),0) rata_rata
        FROM transaksi t WHERE {date_filter}
    """)
    summary = cursor.fetchone() or {"total_transaksi":0,"total_penjualan":0,"rata_rata":0}

    cursor.execute(f"""
        SELECT metode_bayar, COUNT(*) jumlah, COALESCE(SUM(total_harga),0) total
        FROM transaksi t WHERE {date_filter}
        GROUP BY metode_bayar
    """)
    per_metode = cursor.fetchall()

    cursor.execute(f"""
        SELECT p.nama_produk, SUM(td.jumlah) qty_terjual, SUM(td.total_harga) total_penjualan
        FROM transaksi_detail td
        JOIN transaksi t ON td.id_transaksi = t.id_transaksi
        JOIN produk p    ON td.id_produk = p.id_produk
        WHERE {date_filter}
        GROUP BY td.id_produk
        ORDER BY qty_terjual DESC
        LIMIT 10
    """)
    top_produk = cursor.fetchall()

    cursor.execute("""
        SELECT DATE(tanggal) tanggal, COUNT(*) jumlah, COALESCE(SUM(total_harga),0) total
        FROM transaksi
        WHERE tanggal >= DATE_SUB(CURDATE(), INTERVAL 7 DAY)
        GROUP BY DATE(tanggal)
        ORDER BY tanggal DESC
    """)
    per_hari = cursor.fetchall()

    db.close()
    return jsonify({"summary":summary,"per_metode":per_metode,"top_produk":top_produk,"per_hari":per_hari})

# ====== KASIR VIEWS ======
@app.get("/kasir")
def kasir_dashboard():
    if session.get("role") != "kasir":
        return redirect(url_for("login"))

    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT id_produk, nama_produk, harga_jual, quantity, kategori FROM produk WHERE quantity > 0 ORDER BY nama_produk")
    products = cursor.fetchall()
    db.close()
    return render_template("kasir.html", products=products, username=session.get("username"))

@app.get("/kasir/transaksi")
def kasir_transaksi():
    if session.get("role") != "kasir":
        return redirect(url_for("login"))
    return render_template("transaksi.html", username=session.get("username"))

@app.get("/kasir/laporan")
def kasir_laporan():
    if session.get("role") != "kasir":
        return redirect(url_for("login"))
    return render_template("laporan.html", username=session.get("username"))

# ====== ADMIN VIEW ======
@app.get("/admin")
@admin_required
def admin_dashboard():
    # data diambil via fetch dari /api/admin/* dan blueprint endpoints
    return render_template("admin.html", username=session.get("username"))

# ====== ADMIN APIS ======
@app.get("/api/admin/stats")
def admin_stats():
    if session.get("role") != "admin":
        return jsonify({"error": "Unauthorized"}), 401

    db = get_db()
    c = db.cursor(dictionary=True)

    c.execute("SELECT COUNT(*) AS total_produk FROM produk")
    total_produk = c.fetchone()["total_produk"]

    c.execute("SELECT COALESCE(SUM(quantity),0) AS total_unit FROM produk")
    total_unit = int(c.fetchone()["total_unit"])

    c.execute("SELECT COALESCE(SUM(quantity * harga_supplier),0) AS nilai_persediaan FROM produk")
    nilai_persediaan = float(c.fetchone()["nilai_persediaan"])

    c.execute("SELECT COALESCE(SUM(quantity * harga_jual),0) AS potensi_omzet FROM produk")
    potensi_omzet = float(c.fetchone()["potensi_omzet"])

    threshold = int(request.args.get("threshold", 10))
    c.execute("SELECT COUNT(*) AS low_count FROM produk WHERE quantity <= %s", (threshold,))
    low_count = int(c.fetchone()["low_count"])

    db.close()
    return jsonify({
        "total_produk": total_produk,
        "total_unit": total_unit,
        "nilai_persediaan": nilai_persediaan,
        "potensi_omzet": potensi_omzet,
        "low_stock": low_count,
        "threshold": threshold
    })

@app.get("/api/admin/produk")
def admin_produk_list():
    if session.get("role") != "admin":
        return jsonify({"error": "Unauthorized"}), 401

    q         = (request.args.get("q") or "").strip()
    page      = max(1, int(request.args.get("page", 1)))
    per_page  = min(200, max(10, int(request.args.get("per_page", 50))))
    sort_by   = request.args.get("sort_by", "nama_produk")
    sort_dir  = request.args.get("sort_dir", "asc").lower()
    allowed   = {"id_produk","nama_produk","quantity","harga_supplier","harga_jual","berat"}
    if sort_by not in allowed:
        sort_by = "nama_produk"
    order = "ASC" if sort_dir == "asc" else "DESC"

    offset = (page - 1) * per_page

    db = get_db()
    c = db.cursor(dictionary=True)

    base_sql = "FROM produk WHERE 1=1"
    params   = []

    if q:
        base_sql += " AND (nama_produk LIKE %s OR CAST(id_produk AS CHAR) LIKE %s)"
        like = f"%{q}%"
        params.extend([like, like])

    c.execute(f"SELECT COUNT(*) AS cnt {base_sql}", params)
    total = c.fetchone()["cnt"]

    c.execute(
        f"""SELECT id_produk, nama_produk, quantity, harga_supplier, harga_jual, berat
            {base_sql}
            ORDER BY {sort_by} {order}
            LIMIT %s OFFSET %s""",
        params + [per_page, offset]
    )
    rows = c.fetchall()
    db.close()

    return jsonify({
        "items": rows,
        "page": page,
        "per_page": per_page,
        "total": total,
        "pages": (total + per_page - 1) // per_page
    })

# ------------------ REGISTER BLUEPRINTS ------------------
try:
    from orders import orders_bp
    app.register_blueprint(orders_bp, url_prefix="/api/orders")
except Exception:
    pass

try:
    from cart import cart_bp
    app.register_blueprint(cart_bp, url_prefix="/api/cart")
except Exception:
    pass

try:
    from supplier import supplier_bp
    app.register_blueprint(supplier_bp, url_prefix="/api/supplier")
except Exception:
    pass

try:
    from supplier2 import supplier2_bp
    app.register_blueprint(supplier2_bp, url_prefix="/api/supplier2")
except Exception:
    pass

try:
    from get_product import receiver_bp
    app.register_blueprint(receiver_bp)   # /api/distributor-events
except Exception as e:
   print("WARN: gagal load receiver_bp:", e)


if __name__ == "__main__":
    app.run(port=5004, debug=True)
