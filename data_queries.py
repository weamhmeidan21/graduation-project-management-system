def get_proposals_data(cur):
    cur.execute("""
        SELECT pr.proposal_id, pr.title, pr.description, pr.submission_date,
               pr.proposal_status, p.title AS project_title
        FROM proposal pr
        JOIN project p ON pr.project_id = p.project_id
        ORDER BY pr.proposal_id;
    """)
    return cur.fetchall()


def get_available_projects_for_proposal(cur, current_project_id=None):
    if current_project_id is None:
        cur.execute("""
            SELECT p.project_id, p.title
            FROM project p
            LEFT JOIN proposal pr ON p.project_id = pr.project_id
            WHERE pr.proposal_id IS NULL
            ORDER BY p.title;
        """)
    else:
        cur.execute("""
            SELECT p.project_id, p.title
            FROM project p
            LEFT JOIN proposal pr
                ON p.project_id = pr.project_id AND pr.project_id <> %s
            WHERE pr.proposal_id IS NULL OR p.project_id = %s
            ORDER BY p.title;
        """, (current_project_id, current_project_id))

    return cur.fetchall()


def get_projects_list(cur):
    cur.execute("""
        SELECT project_id, title
        FROM project
        ORDER BY title;
    """)
    return cur.fetchall()


def get_submissions_data(cur):
    cur.execute("""
        SELECT s.submission_id, s.submission_type, s.submission_date,
               s.remarks, p.title AS project_title
        FROM submission s
        JOIN project p ON s.project_id = p.project_id
        ORDER BY s.submission_id;
    """)
    return cur.fetchall()


def get_submission_options(cur):
    cur.execute("""
        SELECT submission_id, submission_type
        FROM submission
        ORDER BY submission_id;
    """)
    return cur.fetchall()


def get_documents_data(cur):
    cur.execute("""
        SELECT d.document_id, d.file_type, d.file_name, d.file_path,
               s.submission_type
        FROM document d
        JOIN submission s ON d.submission_id = s.submission_id
        ORDER BY d.document_id;
    """)
    return cur.fetchall()


def get_supervisor_options(cur):
    cur.execute("""
        SELECT supervisor_id, full_name
        FROM supervisor
        ORDER BY full_name;
    """)
    return cur.fetchall()


def get_feedbacks_data(cur):
    cur.execute("""
        SELECT f.feedback_id, f.feedback_text, f.feedback_date,
               s.submission_type, sp.full_name
        FROM feedback f
        JOIN submission s ON f.submission_id = s.submission_id
        JOIN supervisor sp ON f.supervisor_id = sp.supervisor_id
        ORDER BY f.feedback_id;
    """)
    return cur.fetchall()


def get_evaluations_data(cur):
    cur.execute("""
        SELECT e.evaluation_id, e.evaluator_name, e.score, e.comments,
               e.evaluation_date, p.title
        FROM evaluation e
        JOIN project p ON e.project_id = p.project_id
        ORDER BY e.evaluation_id;
    """)
    return cur.fetchall()


def get_rooms_list(cur):
    cur.execute("""
        SELECT room_id, room_name
        FROM room
        ORDER BY room_name;
    """)
    return cur.fetchall()


def get_presentations_data(cur):
    cur.execute("""
        SELECT pr.presentation_id, pr.presentation_date, pr.presentation_time,
               p.title, r.room_name
        FROM presentation pr
        JOIN project p ON pr.project_id = p.project_id
        JOIN room r ON pr.room_id = r.room_id
        ORDER BY pr.presentation_id;
    """)
    return cur.fetchall()


def get_available_projects_for_presentation(cur, current_project_id=None):
    if current_project_id is None:
        cur.execute("""
            SELECT p.project_id, p.title
            FROM project p
            LEFT JOIN presentation pr ON p.project_id = pr.project_id
            WHERE pr.presentation_id IS NULL
            ORDER BY p.title;
        """)
    else:
        cur.execute("""
            SELECT p.project_id, p.title
            FROM project p
            LEFT JOIN presentation pr
                ON p.project_id = pr.project_id AND pr.project_id <> %s
            WHERE pr.presentation_id IS NULL OR p.project_id = %s
            ORDER BY p.title;
        """, (current_project_id, current_project_id))

    return cur.fetchall()


def get_deadlines_data(cur):
    cur.execute("""
        SELECT d.deadline_id, d.deadline_type, d.due_date, p.title
        FROM deadline d
        JOIN project p ON d.project_id = p.project_id
        ORDER BY d.deadline_id;
    """)
    return cur.fetchall()
