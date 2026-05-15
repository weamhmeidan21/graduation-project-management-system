-- 1. Show all students with their department and group
SELECT s.full_name, s.email, d.department_name, pg.group_name
FROM student s
LEFT JOIN department d ON s.department_id = d.department_id
LEFT JOIN project_group pg ON s.group_id = pg.group_id;

-- 2. Show all projects with supervisor names
SELECT p.title, p.status, sp.full_name AS supervisor_name
FROM project p
JOIN supervisor sp ON p.supervisor_id = sp.supervisor_id;

-- 3. Show proposals and their status
SELECT pr.title AS proposal_title, pr.proposal_status, p.title AS project_title
FROM proposal pr
JOIN project p ON pr.project_id = p.project_id;

-- 4. Show submissions for each project
SELECT s.submission_id, s.submission_type, s.submission_date, s.remarks, p.title AS project_title
FROM submission s
JOIN project p ON s.project_id = p.project_id;

-- 5. Show feedback on submissions
SELECT f.feedback_text, f.feedback_date, sp.full_name AS supervisor_name, s.submission_id
FROM feedback f
JOIN supervisor sp ON f.supervisor_id = sp.supervisor_id
JOIN submission s ON f.submission_id = s.submission_id;

-- 6. Show presentation details
SELECT p.title AS project_title, r.room_name, pr.presentation_date, pr.presentation_time
FROM presentation pr
JOIN project p ON pr.project_id = p.project_id
JOIN room r ON pr.room_id = r.room_id;

-- 7. Show project deadlines
SELECT p.title AS project_title, d.deadline_type, d.due_date
FROM deadline d
JOIN project p ON d.project_id = p.project_id
ORDER BY d.due_date;

-- 8. Show project evaluations
SELECT p.title AS project_title, e.evaluator_name, e.score, e.comments
FROM evaluation e
JOIN project p ON e.project_id = p.project_id;