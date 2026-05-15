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

bp = Blueprint("projects", __name__)


@bp.route("/projects", methods=["GET", "POST"])
def projects():
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        status = request.form.get("status")
        start_date = request.form.get("start_date")
        supervisor_id = request.form.get("supervisor_id")
        group_id = request.form.get("group_id")

        cur.execute("""
            INSERT INTO project (title, description, status, start_date, supervisor_id, group_id)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (title, description, status, start_date, supervisor_id, group_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("projects.projects"))

    cur.execute("""
        SELECT p.project_id, p.title, p.description, p.status, p.start_date,
               s.full_name AS supervisor_name,
               pg.group_name
        FROM project p
        JOIN supervisor s ON p.supervisor_id = s.supervisor_id
        JOIN project_group pg ON p.group_id = pg.group_id
        ORDER BY p.project_id;
    """)
    projects_data = cur.fetchall()

    cur.execute("""
        SELECT supervisor_id, full_name
        FROM supervisor
        ORDER BY full_name;
    """)
    supervisors = cur.fetchall()

    cur.execute("""
        SELECT pg.group_id, pg.group_name
        FROM project_group pg
        LEFT JOIN project p ON pg.group_id = p.group_id
        WHERE p.project_id IS NULL
        ORDER BY pg.group_name;
    """)
    groups = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "projects.html",
        projects=projects_data,
        supervisors=supervisors,
        groups=groups
    )


@bp.route("/delete-project/<int:project_id>", methods=["POST"])
def delete_project(project_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT submission_id FROM submission WHERE project_id = %s", (project_id,))
    submission_ids = [row[0] for row in cur.fetchall()]

    for submission_id in submission_ids:
        cur.execute("DELETE FROM feedback WHERE submission_id = %s", (submission_id,))
        cur.execute("DELETE FROM document WHERE submission_id = %s", (submission_id,))

    cur.execute("DELETE FROM submission WHERE project_id = %s", (project_id,))
    cur.execute("DELETE FROM evaluation WHERE project_id = %s", (project_id,))
    cur.execute("DELETE FROM presentation WHERE project_id = %s", (project_id,))
    cur.execute("DELETE FROM deadline WHERE project_id = %s", (project_id,))
    cur.execute("DELETE FROM proposal WHERE project_id = %s", (project_id,))
    cur.execute("DELETE FROM project WHERE project_id = %s", (project_id,))
    conn.commit()

    cur.close()
    conn.close()

    return redirect(url_for("projects.projects"))


@bp.route("/edit-project/<int:project_id>", methods=["GET", "POST"])
def edit_project(project_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        status = request.form.get("status")
        start_date = request.form.get("start_date")
        supervisor_id = request.form.get("supervisor_id")
        group_id = request.form.get("group_id")

        cur.execute("""
            UPDATE project
            SET title = %s,
                description = %s,
                status = %s,
                start_date = %s,
                supervisor_id = %s,
                group_id = %s
            WHERE project_id = %s
        """, (title, description, status, start_date, supervisor_id, group_id, project_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("projects.projects"))

    cur.execute("""
        SELECT project_id, title, description, status, start_date, supervisor_id, group_id
        FROM project
        WHERE project_id = %s
    """, (project_id,))
    project = cur.fetchone()

    cur.execute("""
        SELECT supervisor_id, full_name
        FROM supervisor
        ORDER BY full_name;
    """)
    supervisors = cur.fetchall()

    cur.execute("""
        SELECT pg.group_id, pg.group_name
        FROM project_group pg
        LEFT JOIN project p ON pg.group_id = p.group_id AND p.project_id <> %s
        WHERE p.project_id IS NULL
        ORDER BY pg.group_name;
    """, (project_id,))
    groups = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "edit_project.html",
        project=project,
        supervisors=supervisors,
        groups=groups
    )
