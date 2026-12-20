"""Server-side validation for the To-Do application."""

from __future__ import annotations

from datetime import date, datetime

TITLE_MAX = 80

MESSAGES = {
    'no_title': 'Please type what needs doing.',
    'too_long': 'Please keep it to {max} characters or fewer (this one has {length}).',
    'duplicate': 'That task is already on your list.',
    'bad_date': 'Please pick a real date, such as 2026-12-31.',
    'past_date': 'That date has passed. Pick today or a later day.',
}


def check_task_form(form, open_titles: list[str], today: date) -> tuple[dict, dict]:
    """Validate the task title and optional due date."""

    errors = {}

    title = ' '.join(form.get('title', '').split())
    due_text = form.get('due', '').strip()
    due = None

    if not title:
        errors['title'] = MESSAGES['no_title']

    elif len(title) > TITLE_MAX:
        errors['title'] = MESSAGES['too_long'].format(
            max=TITLE_MAX,
            length=len(title)
        )

    elif title.casefold() in {
        ' '.join(item.split()).casefold()
        for item in open_titles
    }:
        errors['title'] = MESSAGES['duplicate']

    if due_text:
        try:
            parsed_date = datetime.strptime(
                due_text, '%Y-%m-%d'
            ).date()

            if parsed_date.isoformat() != due_text:
                errors['due'] = MESSAGES['bad_date']
            else:
                due = parsed_date.isoformat()

                if parsed_date < today:
                    errors['due'] = MESSAGES['past_date']

        except ValueError:
            errors['due'] = MESSAGES['bad_date']

    task = {
        'title': title,
        'due': due
    }

    return task, errors
