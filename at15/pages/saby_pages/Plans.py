from atf.ui import *
from atf import *
from controls import *


class Plans(Region):
    """Реестр отгулов"""

    add_btn = ExtControlsDropdownAddButton()
    plans_list = ControlsTreeGridView(By.CSS_SELECTOR, '.edo3-Browser-view', 'Список планов')

    def open(self):
        """Открываем реестр планирования"""

        self.check_page_load_wasaby()
        self.plans_list.should_be(Visible)

    def create(self):
        """Создаем новый план работ"""

        self.add_btn.select('План работ')

    def check_plan(self, **kwargs):
        """Проверяем правильно ли заполнен план"""

        if 'Перечень' in kwargs.keys():
            self.plans_list.item(contains_text=kwargs['Перечень']).should_be(Displayed).click()
            from at15.pages.PM.Plans.Dialog import Dialog

            dialog = Dialog(self.driver)
            dialog.plan_consumer.should_be(ContainsText(kwargs['Заказчик']))
            dialog.plan_author.should_be(ContainsText(kwargs['Объект']))
            dialog.plan_list.item(contains_text=kwargs['Перечень']).should_be(Displayed)
            dialog.close()

    def delete_plan(self, **kwargs):
        """Удаляем план"""

        self.plans_list.item(contains_text=kwargs['Перечень']).select_menu_actions('Удалить')
        self.popup_confirmation.confirm()
        self.plans_list.item(contains_text=kwargs['Перечень']).should_not_be(Displayed)
