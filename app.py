from flask import Flask, request, jsonify
import psycopg2

app = Flask(__name__)

# -----------------------------
# Database Connection
# -----------------------------
conn = psycopg2.connect(
    host="localhost",
    database="Resource Booking System",
    user="postgres",
    password="vijay",
    port=5432
)

# -----------------------------
# Home Route
# -----------------------------
@app.route("/")
def home():
    return "Flask server is running!!!!"

# -----------------------------
# Add User (POST)
# -----------------------------
@app.route("/adduser", methods=["POST"])
def add_user():
    data = request.json

    if not data or "name" not in data or "email" not in data or "user_role" not in data:
        return jsonify({"error": "Invalid input"}), 400

    try:
        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO users (name, email, dept, user_role)
            VALUES (%s, %s, %s, %s)
            RETURNING user_id;
            """,
            (
                data["name"],
                data["email"],
                data.get("dept"),
                data["user_role"]
            )
        )

        user_id = cur.fetchone()[0]
        conn.commit()
        cur.close()

        return jsonify({
            "message": "User created",
            "user_id": user_id
        }), 201

    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/viewusers",methods=["GET"])
def view_users():
    cur = conn.cursor()

    cur.execute("""
        select * from users;
    """)
    rows = cur.fetchall()
    return jsonify({
        "message":rows
    }),201


# -----------------------------
# Run Server
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
