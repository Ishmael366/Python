# Commonplace

A complete member journal: registration, salted password hashes, Flask-Login sessions, WTForms validation and CSRF protection, Bootstrap form rendering, administrator-only story creation/editing/deletion, member comments, and a protected file download. The final build covers the successive forms, REST-blog and authenticated-blog stages without publishing duplicate copies of each intermediate version.

Install requirements.txt in a Python 3.11+ environment, set SECRET_KEY to a private persistent value and ADMIN_EMAIL to the owner email, then run python app.py. Register that email through the interface to manage stories. The server binds to 127.0.0.1:5000. No account is created automatically and there are no committed credentials. Use HTTPS and secure session cookies when adapting this local build for public hosting.

Run python -B -m unittest -v. New dependencies were not installed on the Mac; remote verification is recorded separately. Tests cover hash storage, authentication, role checks, protected downloads, relational comments, deletion, escaped content, login throttling and CSRF enforcement.
