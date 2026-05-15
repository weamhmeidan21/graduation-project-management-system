from flask import Flask
from routes.auth_routes import bp as auth_bp
from routes.dashboard_routes import bp as dashboard_bp
from routes.deadlines_routes import bp as deadlines_bp
from routes.documents_routes import bp as documents_bp
from routes.evaluations_routes import bp as evaluations_bp
from routes.feedbacks_routes import bp as feedbacks_bp
from routes.presentations_routes import bp as presentations_bp
from routes.projects_routes import bp as projects_bp
from routes.proposals_routes import bp as proposals_bp
from routes.students_routes import bp as students_bp
from routes.submissions_routes import bp as submissions_bp

app = Flask(__name__)
app.secret_key = "gpms_secret_key"

app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(students_bp)
app.register_blueprint(projects_bp)
app.register_blueprint(proposals_bp)
app.register_blueprint(submissions_bp)
app.register_blueprint(documents_bp)
app.register_blueprint(feedbacks_bp)
app.register_blueprint(evaluations_bp)
app.register_blueprint(presentations_bp)
app.register_blueprint(deadlines_bp)

legacy_endpoint_aliases = {
    "login": "/",
    "dashboard": "/dashboard",
    "students": "/students",
    "delete_student": "/delete-student/<int:student_id>",
    "edit_student": "/edit-student/<int:student_id>",
    "projects": "/projects",
    "delete_project": "/delete-project/<int:project_id>",
    "edit_project": "/edit-project/<int:project_id>",
    "proposals": "/proposals",
    "delete_proposal": "/delete-proposal/<int:proposal_id>",
    "edit_proposal": "/edit-proposal/<int:proposal_id>",
    "submissions": "/submissions",
    "delete_submission": "/delete-submission/<int:submission_id>",
    "edit_submission": "/edit-submission/<int:submission_id>",
    "documents": "/documents",
    "delete_document": "/delete-document/<int:document_id>",
    "edit_document": "/edit-document/<int:document_id>",
    "feedbacks": "/feedbacks",
    "delete_feedback": "/delete-feedback/<int:feedback_id>",
    "edit_feedback": "/edit-feedback/<int:feedback_id>",
    "evaluations": "/evaluations",
    "delete_evaluation": "/delete-evaluation/<int:evaluation_id>",
    "edit_evaluation": "/edit-evaluation/<int:evaluation_id>",
    "presentations": "/presentations",
    "delete_presentation": "/delete-presentation/<int:presentation_id>",
    "edit_presentation": "/edit-presentation/<int:presentation_id>",
    "deadlines": "/deadlines",
    "delete_deadline": "/delete-deadline/<int:deadline_id>",
    "edit_deadline": "/edit-deadline/<int:deadline_id>",
    "forgot_password": "/forgot-password",
    "reset_password": "/reset-password/<int:user_id>",
    "logout": "/logout",
}

for endpoint, rule in legacy_endpoint_aliases.items():
    app.add_url_rule(rule, endpoint=endpoint, build_only=True)

if __name__ == "__main__":
    app.run(debug=True)
