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

bp = Blueprint("documents", __name__)


@bp.route("/documents", methods=["GET", "POST"])
def documents():
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        file_type = request.form.get("file_type")
        file_name = request.form.get("file_name")
        file_path = request.form.get("file_path")
        submission_id = request.form.get("submission_id")

        cur.execute("""
            INSERT INTO document (file_type, file_name, file_path, submission_id)
            VALUES (%s, %s, %s, %s)
        """, (file_type, file_name, file_path, submission_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("documents.documents"))

    documents_data = get_documents_data(cur)
    submissions = get_submission_options(cur)

    cur.close()
    conn.close()

    return render_template(
        "documents.html",
        documents=documents_data,
        submissions=submissions
    )


@bp.route("/delete-document/<int:document_id>", methods=["POST"])
def delete_document(document_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM document WHERE document_id = %s", (document_id,))
    conn.commit()

    cur.close()
    conn.close()

    return redirect(url_for("documents.documents"))


@bp.route("/edit-document/<int:document_id>", methods=["GET", "POST"])
def edit_document(document_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        file_type = request.form.get("file_type")
        file_name = request.form.get("file_name")
        file_path = request.form.get("file_path")
        submission_id = request.form.get("submission_id")

        cur.execute("""
            UPDATE document
            SET file_type = %s,
                file_name = %s,
                file_path = %s,
                submission_id = %s
            WHERE document_id = %s
        """, (file_type, file_name, file_path, submission_id, document_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("documents.documents"))

    cur.execute("""
        SELECT document_id, file_type, file_name, file_path, submission_id
        FROM document
        WHERE document_id = %s
    """, (document_id,))
    document = cur.fetchone()

    submissions = get_submission_options(cur)

    cur.close()
    conn.close()

    return render_template(
        "edit_document.html",
        document=document,
        submissions=submissions
    )
