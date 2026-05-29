from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, TextAreaField, SelectField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError
from app.models import User


class RegisterForm(FlaskForm):
    username = StringField("Tên đăng nhập", validators=[DataRequired(), Length(3, 64)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Mật khẩu", validators=[DataRequired(), Length(min=6)])
    confirm = PasswordField("Xác nhận mật khẩu", validators=[DataRequired(), EqualTo("password", "Mật khẩu không khớp")])
    submit = SubmitField("Đăng ký")

    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError("Tên đăng nhập đã tồn tại.")

    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError("Email đã được sử dụng.")


class LoginForm(FlaskForm):
    username = StringField("Tên đăng nhập", validators=[DataRequired()])
    password = PasswordField("Mật khẩu", validators=[DataRequired()])
    remember = BooleanField("Ghi nhớ đăng nhập")
    submit = SubmitField("Đăng nhập")


class NoteForm(FlaskForm):
    title = StringField("Tiêu đề", validators=[DataRequired(), Length(1, 200)])
    content = TextAreaField("Nội dung", validators=[DataRequired()])
    category = SelectField("Danh mục", choices=[
        ("Chung", "Chung"),
        ("Công việc", "Công việc"),
        ("Học tập", "Học tập"),
        ("Cá nhân", "Cá nhân"),
        ("Ý tưởng", "Ý tưởng"),
    ])
    color = SelectField("Màu", choices=[
        ("#fef3c7", "Vàng"),
        ("#dbeafe", "Xanh dương"),
        ("#dcfce7", "Xanh lá"),
        ("#fce7f3", "Hồng"),
        ("#ede9fe", "Tím"),
        ("#fed7aa", "Cam"),
    ])
    pinned = BooleanField("Ghim ghi chú")
    attachment = FileField("Tệp đính kèm", validators=[FileAllowed(
        ["png", "jpg", "jpeg", "gif", "pdf", "txt", "docx"], "Định dạng không hợp lệ!"
    )])
    submit = SubmitField("Lưu")
