from allauth.account.forms import LoginForm

from dataclasses import dataclass


@dataclass
class AllAuthFiedls:
    login: str = "login"
    password: str = "password"


class CustomLoginForm(LoginForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields[AllAuthFiedls.login].widget.attrs.update(
            {"placeholder": "Email or Username", "class": "form-control"}
        )
        self.fields[AllAuthFiedls.password].widget.attrs.update(
            {"placeholder": "Password", "class": "form-control"}
        )

    def login(self, *args, **kwargs):

        # Add your own processing here.

        # You must return the original result.
        return super().login(*args, **kwargs)
