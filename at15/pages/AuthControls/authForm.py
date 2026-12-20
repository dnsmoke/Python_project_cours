from atf.ui import *
from controls import *


class Adaptive(Region):
    """Страница авторизации"""
    login = ControlsInputText(SabyBy.DATA_QA, 'auth-AdaptiveLoginForm__login', 'Логин')
    password = ControlsInputText(SabyBy.DATA_QA, 'auth-AdaptiveLoginForm__password', 'Пароль')
    login_btn = ControlsButton(SabyBy.DATA_QA, 'auth-AdaptiveLoginForm__checkSignInTypeButton', 'Подтвердить логин')
    sign_in = ControlsButton(SabyBy.DATA_QA, 'auth-AdaptiveLoginForm__signInButton', 'Подтвердить пароль')

    def auth(self, login: str, password: str):
        """Авторизация
        :param login: логин
        :param password: пароль
        """

        self.browser.open(self.config.get('SITE_PLANS'))
        self.login.type_in(login)
        self.login.should_be(ExactText(login))
        self.login_btn.click()
        self.password.type_in(password)
        self.sign_in.click()
        self.password.should_not_be(Displayed, wait_time=True)
