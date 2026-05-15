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

bp = Blueprint("presentations", __name__)


@bp.route("/presentations", methods=["GET", "POST"])
def presentations():
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()
    error = None

    if request.method == "POST":
        presentation_date = request.form.get("presentation_date")
        presentation_time = request.form.get("presentation_time")
        project_id = request.form.get("project_id")
        room_id = request.form.get("room_id")

        cur.execute("SELECT presentation_id FROM presentation WHERE project_id = %s", (project_id,))
        existing_presentation = cur.fetchone()

        if existing_presentation:
            error = "This project already has a presentation. Please choose another project."
        else:
            cur.execute("""
                INSERT INTO presentation (presentation_date, presentation_time, project_id, room_id)
                VALUES (%s, %s, %s, %s)
            """, (presentation_date, presentation_time, project_id, room_id))

            conn.commit()
            cur.close()
            conn.close()
            return redirect(url_for("presentations.presentations"))

    presentations_data = get_presentations_data(cur)
    projects = get_available_projects_for_presentation(cur)
    rooms = get_rooms_list(cur)

    cur.close()
    conn.close()

    return render_template(
        "presentations.html",
        presentations=presentations_data,
        projects=projects,
        rooms=rooms,
        error=error
    )


@bp.route("/delete-presentation/<int:presentation_id>", methods=["POST"])
def delete_presentation(presentation_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM presentation WHERE presentation_id = %s", (presentation_id,))
    conn.commit()

    cur.close()
    conn.close()

    return redirect(url_for("presentations.presentations"))


@bp.route("/edit-presentation/<int:presentation_id>", methods=["GET", "POST"])
def edit_presentation(presentation_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()
    error = None

    if request.method == "POST":
        presentation_date = request.form.get("presentation_date")
        presentation_time = request.form.get("presentation_time")
        project_id = request.form.get("project_id")
        room_id = request.form.get("room_id")

        cur.execute("""
            SELECT presentation_id
            FROM presentation
            WHERE project_id = %s AND presentation_id <> %s
        """, (project_id, presentation_id))
        existing_presentation = cur.fetchone()

        if existing_presentation:
            error = "This project already has a presentation. Please choose another project."
        else:
            cur.execute("""
                UPDATE presentation
                SET presentation_date = %s,
                    presentation_time = %s,
                    project_id = %s,
                    room_id = %s
                WHERE presentation_id = %s
            """, (presentation_date, presentation_time, project_id, room_id, presentation_id))

            conn.commit()
            cur.close()
            conn.close()
            return redirect(url_for("presentations.presentations"))

    cur.execute("""
        SELECT presentation_id, presentation_date, presentation_time, project_id, room_id
        FROM presentation
        WHERE presentation_id = %s
    """, (presentation_id,))
    presentation = cur.fetchone()

    projects = get_available_projects_for_presentation(cur, presentation[3])
    rooms = get_rooms_list(cur)

    cur.close()
    conn.close()

    return render_template(
        "edit_presentation.html",
        presentation=presentation,
        projects=projects,
        rooms=rooms,
        error=error
    )
