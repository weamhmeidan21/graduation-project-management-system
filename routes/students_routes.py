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

bp = Blueprint("students", __name__)


@bp.route("/students", methods=["GET", "POST"])
def students():
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        full_name = request.form.get("full_name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        department_id = request.form.get("department_id")
        group_id = request.form.get("group_id")

        cur.execute("""
            INSERT INTO student (full_name, email, phone, department_id, group_id)
            VALUES (%s, %s, %s, %s, %s)
        """, (full_name, email, phone, department_id, group_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("students.students"))

    cur.execute("""
        SELECT s.student_id, s.full_name, s.email, s.phone,
               d.department_name, pg.group_name
        FROM student s
        LEFT JOIN department d ON s.department_id = d.department_id
        LEFT JOIN project_group pg ON s.group_id = pg.group_id
        ORDER BY s.student_id;
    """)
    students_data = cur.fetchall()

    cur.execute("SELECT department_id, department_name FROM department ORDER BY department_id;")
    departments = cur.fetchall()

    cur.execute("SELECT group_id, group_name FROM project_group ORDER BY group_id;")
    groups = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "students.html",
        students=students_data,
        departments=departments,
        groups=groups
    )


@bp.route("/delete-student/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM student WHERE student_id = %s", (student_id,))
    conn.commit()

    cur.close()
    conn.close()

    return redirect(url_for("students.students"))


@bp.route("/edit-student/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    if not is_logged_in():
        return redirect(url_for("auth.login"))

    if not is_admin():
        return "Access denied: Admins only"

    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == "POST":
        full_name = request.form.get("full_name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        department_id = request.form.get("department_id")
        group_id = request.form.get("group_id")

        cur.execute("""
            UPDATE student
            SET full_name = %s,
                email = %s,
                phone = %s,
                department_id = %s,
                group_id = %s
            WHERE student_id = %s
        """, (full_name, email, phone, department_id, group_id, student_id))

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("students.students"))

    cur.execute("""
        SELECT student_id, full_name, email, phone, department_id, group_id
        FROM student
        WHERE student_id = %s
    """, (student_id,))
    student = cur.fetchone()

    cur.execute("SELECT department_id, department_name FROM department ORDER BY department_id;")
    departments = cur.fetchall()

    cur.execute("SELECT group_id, group_name FROM project_group ORDER BY group_id;")
    groups = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "edit_student.html",
        student=student,
        departments=departments,
        groups=groups
    )
