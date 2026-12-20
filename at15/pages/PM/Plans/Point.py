from controls import *
from atf.ui import *
from atf import *


@templatename('PM/Plans/point:Dialog')
class Dialog(DialogTemplate):
    """Диалог пункт плана"""
    work_desc = CustomList(By.CSS_SELECTOR, '[name="userContent"] [name="userContent"]', 'Описание')
    save = ExtControlsButtonsDoubleButton(SabyBy.DATA_QA, 'edo3-ReadOnlyStateTemplate__saveButton', 'Сохранить')
    executors = ControlsButton(By.CSS_SELECTOR, '.plan-PointImplementers__addBtn', 'Добавить исполнителя')

    def create_item(self, **kwargs):
        """
        Создаем пункт плана
        :param kwargs: данные длч создания пункта плана
        """
        self.executors.click()
        if 'Исполнитель' in kwargs.keys():
            from at15.pages.Staff.SelectionNew import Stack
            Stack(self.driver).select(search_text=kwargs['Исполнитель'], search_click=kwargs['Исполнитель'])

        if 'Перечень' in kwargs.keys():
            self.work_desc.click()
            self.work_desc.send_keys(kwargs['Перечень'])
            self.work_desc.item(contains_text=kwargs['Перечень']).should_be(Displayed)

    def save_item(self):
        """Сохраняем пункт плана"""
        self.save.click()
