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

bp = Blueprint("submissions", __name__)


@bp.route("/submissions", methods=["GET", "POST"])
def submissions():
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        submission_type = request.form.get("submission_type")
        submission_date = request.form.get("submission_date")
        remarks = request.form.get("remarks")
        project_id = request.form.get("project_id")

        cur.execute("""
            INSERT INTO submission (submission_type, submission_date, remarks, project_id)
            VALUES (%s, %s, %s, %s)
        """, (submission_type, submission_date, remarks, project_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("submissions.submissions"))

    submissions_data = get_submissions_data(cur)
    projects = get_projects_list(cur)

    cur.close()
    conn.close()

    return render_template(
        "submissions.html",
        submissions=submissions_data,
        projects=projects
    )


@bp.route("/delete-submission/<int:submission_id>", methods=["POST"])
def delete_submission(submission_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM feedback WHERE submission_id = %s", (submission_id,))
    cur.execute("DELETE FROM document WHERE submission_id = %s", (submission_id,))
    cur.execute("DELETE FROM submission WHERE submission_id = %s", (submission_id,))
    conn.commit()

    cur.close()
    conn.close()

    return redirect(url_for("submissions.submissions"))


@bp.route("/edit-submission/<int:submission_id>", methods=["GET", "POST"])
def edit_submission(submission_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        submission_type = request.form.get("submission_type")
        submission_date = request.form.get("submission_date")
        remarks = request.form.get("remarks")
        project_id = request.form.get("project_id")

        cur.execute("""
            UPDATE submission
            SET submission_type = %s,
                submission_date = %s,
                remarks = %s,
                project_id = %s
            WHERE submission_id = %s
        """, (submission_type, submission_date, remarks, project_id, submission_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("submissions.submissions"))

    cur.execute("""
        SELECT submission_id, submission_type, submission_date, remarks, project_id
        FROM submission
        WHERE submission_id = %s
    """, (submission_id,))
    submission = cur.fetchone()

    projects = get_projects_list(cur)

    cur.close()
    conn.close()

    return render_template(
        "edit_submission.html",
        submission=submission,
        projects=projects
    )
