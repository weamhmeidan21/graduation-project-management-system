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

bp = Blueprint("evaluations", __name__)


@bp.route("/evaluations", methods=["GET", "POST"])
def evaluations():
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        evaluator_name = request.form.get("evaluator_name")
        score = request.form.get("score")
        comments = request.form.get("comments")
        evaluation_date = request.form.get("evaluation_date")
        project_id = request.form.get("project_id")

        cur.execute("""
            INSERT INTO evaluation (evaluator_name, score, comments, evaluation_date, project_id)
            VALUES (%s, %s, %s, %s, %s)
        """, (evaluator_name, score, comments, evaluation_date, project_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("evaluations.evaluations"))

    evaluations_data = get_evaluations_data(cur)
    projects = get_projects_list(cur)

    cur.close()
    conn.close()

    return render_template(
        "evaluations.html",
        evaluations=evaluations_data,
        projects=projects
    )


@bp.route("/delete-evaluation/<int:evaluation_id>", methods=["POST"])
def delete_evaluation(evaluation_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM evaluation WHERE evaluation_id = %s", (evaluation_id,))
    conn.commit()

    cur.close()
    conn.close()

    return redirect(url_for("evaluations.evaluations"))


@bp.route("/edit-evaluation/<int:evaluation_id>", methods=["GET", "POST"])
def edit_evaluation(evaluation_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        evaluator_name = request.form.get("evaluator_name")
        score = request.form.get("score")
        comments = request.form.get("comments")
        evaluation_date = request.form.get("evaluation_date")
        project_id = request.form.get("project_id")

        cur.execute("""
            UPDATE evaluation
            SET evaluator_name = %s,
                score = %s,
                comments = %s,
                evaluation_date = %s,
                project_id = %s
            WHERE evaluation_id = %s
        """, (evaluator_name, score, comments, evaluation_date, project_id, evaluation_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("evaluations.evaluations"))

    cur.execute("""
        SELECT evaluation_id, evaluator_name, score, comments, evaluation_date, project_id
        FROM evaluation
        WHERE evaluation_id = %s
    """, (evaluation_id,))
    evaluation = cur.fetchone()

    projects = get_projects_list(cur)

    cur.close()
    conn.close()

    return render_template(
        "edit_evaluation.html",
        evaluation=evaluation,
        projects=projects
    )
