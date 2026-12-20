"""Flask To-Do Web Application."""

from __future__ import annotations

import os
import secrets
from datetime import date
from pathlib import Path

from flask import Flask, abort, flash, g, redirect, render_template, request, url_for

import db
from forms import check_task_form


def create_app(settings: dict | None = None) -> Flask:

    app = Flask(__name__)

    app.config.update(
        DATABASE=str(Path(app.instance_path) / 'todo.db'),
        SECRET_KEY=os.environ.get('SECRET_KEY') or secrets.token_hex(32),
    )

    app.config.update(settings or {})

    conn = db.connect(app.config['DATABASE'])
    db.create_tables(conn)
    conn.close()

    def get_db():
        if 'db' not in g:
            g.db = db.connect(app.config['DATABASE'])
        return g.db

    @app.teardown_appcontext
    def close_db(error=None):
        conn = g.pop('db', None)
        if conn is not None:
            conn.close()

    @app.template_filter('nice_date')
    def nice_date(text: str) -> str:
        day = date.fromisoformat(text)
        return f'{day:%a} {day.day} {day:%b %Y}'

    def show_list(form=None, errors=None, status=200):
        tasks = db.all_tasks(get_db())
        open_count = sum(1 for task in tasks if not task['done'])

        page = render_template(
            'index.html',
            tasks=tasks,
            form=form or {},
            errors=errors or {},
            open_count=open_count,
            done_count=len(tasks) - open_count,
            today=date.today().isoformat()
        )

        return page, status

    @app.get('/')
    def index():
        return show_list()

    @app.post('/tasks')
    def add_task():
        conn = get_db()

        open_titles = [
            task['title']
            for task in db.all_tasks(conn)
            if not task['done']
        ]

        task, errors = check_task_form(
            request.form,
            open_titles,
            date.today()
        )

        if errors:
            return show_list(request.form, errors, 400)

        db.add_task(conn, task['title'], task['due'])

        flash(f"Added: {task['title']}")

        return redirect(url_for('index'))

    @app.post('/tasks/<int:task_id>/done')
    def mark_done(task_id: int):

        done = request.form.get('done') == '1'

        if not db.set_done(get_db(), task_id, done):
            abort(404)

        if done:
            flash('Marked as done.')
        else:
            flash('Moved back to open.')

        return redirect(url_for('index'))

    @app.post('/tasks/<int:task_id>/delete')
    def delete_task(task_id: int):

        if not db.delete_task(get_db(), task_id):
            abort(404)

        flash('Deleted.')

        return redirect(url_for('index'))

    @app.get('/api/tasks')
    def api_tasks():

        tasks = db.all_tasks(get_db())

        return {
            'count': len(tasks),
            'open': sum(1 for task in tasks if not task['done']),
            'tasks': tasks
        }

    @app.errorhandler(404)
    def not_found(error):
        return render_template('not_found.html'), 404

    return app
