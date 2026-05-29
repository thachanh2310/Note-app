import os
import uuid
from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify, current_app, abort
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from app.models import Note
from app.forms import NoteForm

notes_bp = Blueprint("notes", __name__)


def save_attachment(file_storage):
    if not file_storage or not file_storage.filename:
        return None
    filename = secure_filename(file_storage.filename)
    unique = f"{uuid.uuid4().hex}_{filename}"
    path = os.path.join(current_app.config["UPLOAD_FOLDER"], unique)
    file_storage.save(path)
    return unique


@notes_bp.route("/")
@login_required
def list_notes():
    q = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    page = request.args.get("page", 1, type=int)

    query = Note.query.filter_by(user_id=current_user.id)
    if q:
        like = f"%{q}%"
        query = query.filter(db.or_(Note.title.ilike(like), Note.content.ilike(like)))
    if category:
        query = query.filter_by(category=category)

    query = query.order_by(Note.pinned.desc(), Note.updated_at.desc())
    pagination = query.paginate(page=page, per_page=current_app.config["NOTES_PER_PAGE"], error_out=False)

    categories = ["Chung", "Công việc", "Học tập", "Cá nhân", "Ý tưởng"]
    return render_template("notes/list.html",
                           pagination=pagination, notes=pagination.items,
                           q=q, category=category, categories=categories)


@notes_bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    form = NoteForm()
    if form.validate_on_submit():
        note = Note(
            title=form.title.data,
            content=form.content.data,
            category=form.category.data,
            color=form.color.data,
            pinned=form.pinned.data,
            user_id=current_user.id,
            attachment=save_attachment(form.attachment.data),
        )
        db.session.add(note)
        db.session.commit()
        flash("Đã tạo ghi chú.", "success")
        return redirect(url_for("notes.list_notes"))
    return render_template("notes/form.html", form=form, title="Tạo ghi chú")


@notes_bp.route("/<int:note_id>/edit", methods=["GET", "POST"])
@login_required
def edit(note_id):
    note = Note.query.get_or_404(note_id)
    if note.user_id != current_user.id:
        abort(403)
    form = NoteForm(obj=note)
    if form.validate_on_submit():
        note.title = form.title.data
        note.content = form.content.data
        note.category = form.category.data
        note.color = form.color.data
        note.pinned = form.pinned.data
        new_file = save_attachment(form.attachment.data)
        if new_file:
            note.attachment = new_file
        db.session.commit()
        flash("Đã cập nhật.", "success")
        return redirect(url_for("notes.list_notes"))
    return render_template("notes/form.html", form=form, title="Sửa ghi chú", note=note)


@notes_bp.route("/<int:note_id>/delete", methods=["POST"])
@login_required
def delete(note_id):
    note = Note.query.get_or_404(note_id)
    if note.user_id != current_user.id:
        abort(403)
    db.session.delete(note)
    db.session.commit()
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return jsonify({"status": "ok"})
    flash("Đã xoá ghi chú.", "info")
    return redirect(url_for("notes.list_notes"))


@notes_bp.route("/<int:note_id>/toggle-pin", methods=["POST"])
@login_required
def toggle_pin(note_id):
    """AJAX endpoint to toggle pin status."""
    note = Note.query.get_or_404(note_id)
    if note.user_id != current_user.id:
        abort(403)
    note.pinned = not note.pinned
    db.session.commit()
    return jsonify({"status": "ok", "pinned": note.pinned})


@notes_bp.route("/<int:note_id>")
@login_required
def detail(note_id):
    note = Note.query.get_or_404(note_id)
    if note.user_id != current_user.id:
        abort(403)
    return render_template("notes/detail.html", note=note)
