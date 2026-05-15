from flask import Blueprint, render_template, request, redirect, url_for, session
from auth_helpers import is_admin, is_logged_in
from data_queries import (
    get_available_projects_for_presentation,
    get_available_projects_for_proposal,
    get_deadlines_data,
    get_documents_data,
    get_evaluations_data,
    get_feedbacks_data,
    get_presentations_data,
    get_projects_list,
    get_proposals_data,
    get_rooms_list,
    get_submission_options,
    get_submissions_data,
    get_supervisor_options,
)
from db import get_db_connection

bp = Blueprint("auth", __name__)


@bp.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT user_id, full_name, email, role
            FROM users
            WHERE email = %s AND password = %s
        """, (email, password))

        user = cur.fetchone()

        cur.close()
        conn.close()

        if user:
            session["user_id"] = user[0]
            session["full_name"] = user[1]
            session["email"] = user[2]
            session["role"] = user[3]
            return redirect(url_for("dashboard.dashboard"))
        else:
            return render_template("login.html", error="Invalid email or password")

    return render_template("login.html")


@bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        email = request.form.get("email")

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("SELECT user_id, email FROM users WHERE email = %s", (email,))
        user = cur.fetchone()

        cur.close()
        conn.close()

        if user:
            return redirect(url_for("auth.reset_password", user_id=user[0]))
        else:
            return render_template("forgot_password.html", error="Email not found")

    return render_template("forgot_password.html")


@bp.route("/reset-password/<int:user_id>", methods=["GET", "POST"])
def reset_password(user_id):
    if request.method == "POST":
        new_password = request.form.get("new_password")
        confirm_password = request.form.get("confirm_password")

        if new_password != confirm_password:
            return render_template("reset_password.html", user_id=user_id, error="Passwords do not match")

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            UPDATE users
            SET password = %s
            WHERE user_id = %s
        """, (new_password, user_id))

        conn.commit()
        cur.close()
        conn.close()

        return redirect(url_for("auth.login"))

    return render_template("reset_password.html", user_id=user_id)


@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
