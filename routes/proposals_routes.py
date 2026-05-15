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

bp = Blueprint("proposals", __name__)


@bp.route("/proposals", methods=["GET", "POST"])
def proposals():
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()
    error = None

    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        submission_date = request.form.get("submission_date")
        proposal_status = request.form.get("proposal_status")
        project_id = request.form.get("project_id")

        cur.execute("SELECT proposal_id FROM proposal WHERE project_id = %s", (project_id,))
        existing_proposal = cur.fetchone()

        if existing_proposal:
            error = "This project already has a proposal. Please choose another project."
        else:
            cur.execute("""
                INSERT INTO proposal (title, description, submission_date, proposal_status, project_id)
                VALUES (%s, %s, %s, %s, %s)
            """, (title, description, submission_date, proposal_status, project_id))

            conn.commit()
            cur.close()
            conn.close()
            return redirect(url_for("proposals.proposals"))

    proposals_data = get_proposals_data(cur)
    available_projects = get_available_projects_for_proposal(cur)

    cur.close()
    conn.close()

    return render_template(
        "proposals.html",
        proposals=proposals_data,
        projects=available_projects,
        error=error
    )


@bp.route("/delete-proposal/<int:proposal_id>", methods=["POST"])
def delete_proposal(proposal_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM proposal WHERE proposal_id = %s", (proposal_id,))
    conn.commit()

    cur.close()
    conn.close()

    return redirect(url_for("proposals.proposals"))


@bp.route("/edit-proposal/<int:proposal_id>", methods=["GET", "POST"])
def edit_proposal(proposal_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()
    error = None

    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        submission_date = request.form.get("submission_date")
        proposal_status = request.form.get("proposal_status")
        project_id = request.form.get("project_id")

        cur.execute("""
            SELECT proposal_id
            FROM proposal
            WHERE project_id = %s AND proposal_id <> %s
        """, (project_id, proposal_id))
        existing_proposal = cur.fetchone()

        if existing_proposal:
            error = "This project already has a proposal. Please choose another project."
        else:
            cur.execute("""
                UPDATE proposal
                SET title = %s,
                    description = %s,
                    submission_date = %s,
                    proposal_status = %s,
                    project_id = %s
                WHERE proposal_id = %s
            """, (title, description, submission_date, proposal_status, project_id, proposal_id))

            conn.commit()
            cur.close()
            conn.close()
            return redirect(url_for("proposals.proposals"))

    cur.execute("""
        SELECT proposal_id, title, description, submission_date, proposal_status, project_id
        FROM proposal
        WHERE proposal_id = %s
    """, (proposal_id,))
    proposal = cur.fetchone()

    projects = get_available_projects_for_proposal(cur, proposal[5])

    cur.close()
    conn.close()

    return render_template(
        "edit_proposal.html",
        proposal=proposal,
        projects=projects,
        error=error
    )
