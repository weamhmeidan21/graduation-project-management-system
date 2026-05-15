DROP TABLE IF EXISTS feedback CASCADE;
DROP TABLE IF EXISTS document CASCADE;
DROP TABLE IF EXISTS submission CASCADE;
DROP TABLE IF EXISTS evaluation CASCADE;
DROP TABLE IF EXISTS presentation CASCADE;
DROP TABLE IF EXISTS proposal CASCADE;
DROP TABLE IF EXISTS deadline CASCADE;
DROP TABLE IF EXISTS project CASCADE;
DROP TABLE IF EXISTS student CASCADE;
DROP TABLE IF EXISTS supervisor CASCADE;
DROP TABLE IF EXISTS room CASCADE;
DROP TABLE IF EXISTS project_group CASCADE;
DROP TABLE IF EXISTS department CASCADE;
CREATE TABLE department (
    department_id SERIAL PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL
);

CREATE TABLE project_group (
    group_id SERIAL PRIMARY KEY,
    group_name VARCHAR(100) NOT NULL,
    creation_date DATE
);

CREATE TABLE room (
    room_id SERIAL PRIMARY KEY,
    room_name VARCHAR(100) NOT NULL,
    building VARCHAR(100),
    capacity INT
);

CREATE TABLE supervisor (
    supervisor_id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(20),
    department_id INT NOT NULL,
    FOREIGN KEY (department_id) REFERENCES department(department_id)
);

CREATE TABLE student (
    student_id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(20),
    department_id INT NOT NULL,
    group_id INT,
    FOREIGN KEY (department_id) REFERENCES department(department_id),
    FOREIGN KEY (group_id) REFERENCES project_group(group_id)
);
CREATE TABLE project (
    project_id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(50),
    start_date DATE,
    supervisor_id INT NOT NULL,
    group_id INT NOT NULL UNIQUE,
    FOREIGN KEY (supervisor_id) REFERENCES supervisor(supervisor_id),
    FOREIGN KEY (group_id) REFERENCES project_group(group_id)
);

CREATE TABLE presentation (
    presentation_id SERIAL PRIMARY KEY,
    presentation_date DATE,
    presentation_time TIME,
    project_id INT NOT NULL UNIQUE,
    room_id INT NOT NULL,
    FOREIGN KEY (project_id) REFERENCES project(project_id),
    FOREIGN KEY (room_id) REFERENCES room(room_id)
);

CREATE TABLE evaluation (
    evaluation_id SERIAL PRIMARY KEY,
    evaluator_name VARCHAR(100),
    score DECIMAL(5,2),
    comments TEXT,
    evaluation_date DATE,
    project_id INT NOT NULL,
    FOREIGN KEY (project_id) REFERENCES project(project_id)
);

CREATE TABLE submission (
    submission_id SERIAL PRIMARY KEY,
    submission_type VARCHAR(50),
    submission_date DATE,
    remarks TEXT,
    project_id INT NOT NULL,
    FOREIGN KEY (project_id) REFERENCES project(project_id)
);

CREATE TABLE document (
    document_id SERIAL PRIMARY KEY,
    file_type VARCHAR(50),
    file_name VARCHAR(200),
    file_path VARCHAR(255),
    submission_id INT NOT NULL,
    FOREIGN KEY (submission_id) REFERENCES submission(submission_id)
);

CREATE TABLE feedback (
    feedback_id SERIAL PRIMARY KEY,
    feedback_text TEXT,
    feedback_date DATE,
    submission_id INT NOT NULL,
    supervisor_id INT NOT NULL,
    FOREIGN KEY (submission_id) REFERENCES submission(submission_id),
    FOREIGN KEY (supervisor_id) REFERENCES supervisor(supervisor_id)
);

CREATE TABLE deadline (
    deadline_id SERIAL PRIMARY KEY,
    deadline_type VARCHAR(100),
    due_date DATE,
    project_id INT NOT NULL,
    FOREIGN KEY (project_id) REFERENCES project(project_id)
);

CREATE TABLE proposal (
    proposal_id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    submission_date DATE,
    proposal_status VARCHAR(50),
    project_id INT NOT NULL UNIQUE,
    FOREIGN KEY (project_id) REFERENCES project(project_id)
);