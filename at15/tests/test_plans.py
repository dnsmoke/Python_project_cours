from uuid import uuid4

from atf import *
from atf.ui import *
from at15.pages.AuthControls.authForm import Adaptive
from at15.pages.saby_pages.Plans import Plans
from at15.pages.PM.Plans.Dialog import Dialog


class TestContainers(TestCaseUI):

    @classmethod
    @report.step('Аутентификация')
    def setUpClass(cls):
        Adaptive(cls.driver).auth(cls.config.get('USER_LOGIN'), cls.config.get('USER_PASSWORD'))

    def setUp(self):
        self.plan_data = None
        Plans(self.driver).open()

    @report.step('Удаляем тестовый план')
    def tearDown(self):
        if self.plan_data is None:
            return

        self.browser.open(self.config.get('SITE_PLANS'))
        plans = Plans(self.driver)
        plans.open()
        plan = plans.plans_list.item(contains_text=self.plan_data['Перечень'])
        if plan.is_displayed():
            plans.delete_plan(**self.plan_data)

    @report.step('Проверяем механизм создания планов')
    def test_1(self):
        """Проверяем механизм создания планов"""
        plan_data = {'Объект': 'Задач Автотест',
                     'Заказчик': 'Задач Автотест',
                     'Перечень': f'Делаем 15 задание {uuid4().hex}',
                     'Исполнитель': 'Счетчик Задачин'}

        self.plan_data = plan_data

        plans = Plans(self.driver)
        plans.create()
        dialog = Dialog(self.driver)
        dialog.fill_card(**plan_data)
        dialog.save_card()
        plans.check_plan(**plan_data)

