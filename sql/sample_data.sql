INSERT INTO department (department_name)
VALUES 
('Computer Engineering'),
('Computer Science');

INSERT INTO project_group (group_name, creation_date)
VALUES
('Team Alpha', '2026-03-01'),
('Team Beta', '2026-03-02');

INSERT INTO room (room_name, building, capacity)
VALUES
('Room A101', 'Engineering Building', 30),
('Room B202', 'IT Building', 40);

INSERT INTO supervisor (full_name, email, phone, department_id)
VALUES
('Dr. Lina Hasan', 'lina@university.edu', '0599000011', 1),
('Dr. Ahmad Saleh', 'ahmad@university.edu', '0599000012', 2);

INSERT INTO student (full_name, email, phone, department_id, group_id)
VALUES
('Sara Ali', 'sara@student.edu', '0599000001', 1, 1),
('Maha Khaled', 'maha@student.edu', '0599000002', 1, 1),
('Omar Nasser', 'omar@student.edu', '0599000003', 2, 2);

INSERT INTO project (title, description, status, start_date, supervisor_id, group_id)
VALUES
('Graduation Project Management System', 'A system for managing graduation projects at the university', 'In Progress', '2026-03-15', 1, 1),
('Smart Attendance System', 'A database-based attendance tracking project', 'Proposed', '2026-03-20', 2, 2);

INSERT INTO proposal (title, description, submission_date, proposal_status, project_id)
VALUES
('GPMS Proposal', 'Initial proposal for the project', '2026-03-30', 'Approved', 1),
('Attendance Proposal', 'Proposal for attendance system', '2026-03-30', 'Pending', 2);

INSERT INTO submission (submission_type, submission_date, remarks, project_id)
VALUES
('Report', '2026-04-05', 'First report submitted', 1),
('Final Report', '2026-05-20', 'Final version submitted', 1);

INSERT INTO document (file_type, file_name, file_path, submission_id)
VALUES
('PDF', 'first_report.pdf', '/docs/first_report.pdf', 1),
('PDF', 'final_report.pdf', '/docs/final_report.pdf', 2);

INSERT INTO feedback (feedback_text, feedback_date, submission_id, supervisor_id)
VALUES
('Good progress, but improve the ER diagram section.', '2026-04-06', 1, 1);

INSERT INTO evaluation (evaluator_name, score, comments, evaluation_date, project_id)
VALUES
('Dr. Examiner', 88.50, 'Very good work', '2026-06-15', 1);

INSERT INTO presentation (presentation_date, presentation_time, project_id, room_id)
VALUES
('2026-06-10', '10:00:00', 1, 1);

INSERT INTO deadline (deadline_type, due_date, project_id)
VALUES
('Proposal Deadline', '2026-04-01', 1),
('Final Submission Deadline', '2026-05-25', 1);