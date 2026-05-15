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

bp = Blueprint("feedbacks", __name__)


@bp.route("/feedbacks", methods=["GET", "POST"])
def feedbacks():
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        feedback_text = request.form.get("feedback_text")
        feedback_date = request.form.get("feedback_date")
        submission_id = request.form.get("submission_id")
        supervisor_id = request.form.get("supervisor_id")

        cur.execute("""
            INSERT INTO feedback (feedback_text, feedback_date, submission_id, supervisor_id)
            VALUES (%s, %s, %s, %s)
        """, (feedback_text, feedback_date, submission_id, supervisor_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("feedbacks.feedbacks"))

    feedbacks_data = get_feedbacks_data(cur)
    submissions = get_submission_options(cur)
    supervisors = get_supervisor_options(cur)

    cur.close()
    conn.close()

    return render_template(
        "feedbacks.html",
        feedbacks=feedbacks_data,
        submissions=submissions,
        supervisors=supervisors
    )


@bp.route("/delete-feedback/<int:feedback_id>", methods=["POST"])
def delete_feedback(feedback_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM feedback WHERE feedback_id = %s", (feedback_id,))
    conn.commit()

    cur.close()
    conn.close()

    return redirect(url_for("feedbacks.feedbacks"))


@bp.route("/edit-feedback/<int:feedback_id>", methods=["GET", "POST"])
def edit_feedback(feedback_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        feedback_text = request.form.get("feedback_text")
        feedback_date = request.form.get("feedback_date")
        submission_id = request.form.get("submission_id")
        supervisor_id = request.form.get("supervisor_id")

        cur.execute("""
            UPDATE feedback
            SET feedback_text = %s,
                feedback_date = %s,
                submission_id = %s,
                supervisor_id = %s
            WHERE feedback_id = %s
        """, (feedback_text, feedback_date, submission_id, supervisor_id, feedback_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("feedbacks.feedbacks"))

    cur.execute("""
        SELECT feedback_id, feedback_text, feedback_date, submission_id, supervisor_id
        FROM feedback
        WHERE feedback_id = %s
    """, (feedback_id,))
    feedback = cur.fetchone()

    submissions = get_submission_options(cur)
    supervisors = get_supervisor_options(cur)

    cur.close()
    conn.close()

    return render_template(
        "edit_feedback.html",
        feedback=feedback,
        submissions=submissions,
        supervisors=supervisors
    )
