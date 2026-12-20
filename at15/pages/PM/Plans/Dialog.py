from controls import *
from atf.ui import *


@templatename('PM/Plans/dialog:Dialog')
class Dialog(DocumentTemplate):
    """Диалог план работ"""

    plans_target_list = Element(SabyBy.DATA_QA, 'Lookup__showSelector', 'Список объектов планирования')
    customer_elm = Element(SabyBy.DATA_QA, 'edo3-Sticker__mainInfo', 'Укажите заказчика')
    menu_select = ControlsMenuControl(SabyBy.DATA_QA, 'cell"] [name="grid', 'Меню')
    exec_btn = ControlsButton(caption='На выполнение')

    plan_author = Element(SabyBy.DATA_QA, 'SelectedCollection__item__caption', 'Автор плана работ')
    plan_consumer = Element(By.CSS_SELECTOR, '.edo3-Sticker', 'Заказчик')
    plan_list = ControlsTreeGridView(By.CSS_SELECTOR, '[data-qa="list"]', 'Пункты плана')

    def fill_card(self, **kwargs):
        """Заполняем карточку плана работ"""

        if 'Объект' in kwargs.keys():
            self.plans_target_list.click()

            from at15.pages.PM.Plans._scheduling.Selector import Selector

            Selector(self.driver).select(search_text=kwargs['Объект'])

        if 'Заказчик' in kwargs.keys():
            self.customer_elm.click()

            from at15.pages.Addressee.Popup import Stack

            Stack(self.driver).select(search_text=kwargs['Заказчик'])

        self.menu_select.select('Пункт плана')

        from at15.pages.PM.Plans.Point import Dialog as ItemPlanDialog

        item_plan = ItemPlanDialog(self.driver)
        item_plan.create_item(**kwargs)
        item_plan.save_item()
        self.check_open()

    def save_card(self):
        """Сохраняем план работ"""
        self.exec_btn.should_be(Enabled)
        self.exec_btn.click()
