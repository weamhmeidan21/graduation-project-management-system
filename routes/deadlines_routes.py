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

bp = Blueprint("deadlines", __name__)


@bp.route("/deadlines", methods=["GET", "POST"])
def deadlines():
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        deadline_type = request.form.get("deadline_type")
        due_date = request.form.get("due_date")
        project_id = request.form.get("project_id")

        cur.execute("""
            INSERT INTO deadline (deadline_type, due_date, project_id)
            VALUES (%s, %s, %s)
        """, (deadline_type, due_date, project_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("deadlines.deadlines"))

    deadlines_data = get_deadlines_data(cur)
    projects = get_projects_list(cur)

    cur.close()
    conn.close()

    return render_template(
        "deadlines.html",
        deadlines=deadlines_data,
        projects=projects
    )


@bp.route("/delete-deadline/<int:deadline_id>", methods=["POST"])
def delete_deadline(deadline_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM deadline WHERE deadline_id = %s", (deadline_id,))
    conn.commit()

    cur.close()
    conn.close()

    return redirect(url_for("deadlines.deadlines"))


@bp.route("/edit-deadline/<int:deadline_id>", methods=["GET", "POST"])
def edit_deadline(deadline_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        deadline_type = request.form.get("deadline_type")
        due_date = request.form.get("due_date")
        project_id = request.form.get("project_id")

        cur.execute("""
            UPDATE deadline
            SET deadline_type = %s,
                due_date = %s,
                project_id = %s
            WHERE deadline_id = %s
        """, (deadline_type, due_date, project_id, deadline_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("deadlines.deadlines"))

    cur.execute("""
        SELECT deadline_id, deadline_type, due_date, project_id
        FROM deadline
        WHERE deadline_id = %s
    """, (deadline_id,))
    deadline = cur.fetchone()

    projects = get_projects_list(cur)

    cur.close()
    conn.close()

    return render_template(
        "edit_deadline.html",
        deadline=deadline,
        projects=projects
    )
