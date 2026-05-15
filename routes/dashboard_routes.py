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

bp = Blueprint("dashboard", __name__)


@bp.route("/dashboard")
def dashboard():
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM student;")
    total_students = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM project;")
    total_projects = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM supervisor;")
    total_supervisors = cur.fetchone()[0]

    cur.close()
    conn.close()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        total_projects=total_projects,
        total_supervisors=total_supervisors,
        role=session.get("role"),
        full_name=session.get("full_name")
    )
