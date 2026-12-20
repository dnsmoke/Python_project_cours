from atf import *
from atf.ui import *
from auto_test_openTask.pages.auth import Adaptive
from auto_test_openTask.pages.navigation import Navigation
from auto_test_openTask.pages.tasks import TasksFromMe
from auto_test_openTask.pages.task_card import TaskCard


class TestOpenTask(TestCaseUI):
    """Поиск существующей задачи и проверка её карточки."""

    @classmethod
    @report.step('Аутентификация')
    def setUpClass(cls):
        Adaptive(cls.driver).auth(
            cls.config.get('USER_LOGIN'),
            cls.config.get('USER_PASSWORD')
        )

    @report.step('Находим задачу в реестре «От меня» и открываем карточку')
    def test_open_task_from_me(self):
        """Открыть найденную задачу; заголовок и полный текст карточки совпадают с ожидаемыми."""
        task_data = {
            'Заголовок': 'Задача в разработку',
            'Текст': 'Прошу разработать автотесты, покрывающие функционал ценников и этикеток'
        }

        Navigation(self.driver).open_tasks_from_me()
        tasks = TasksFromMe(self.driver)
        tasks.check_open()
        tasks.check_add_button()
        tasks.focus_search()
        tasks.fill_search(task_data['Текст'])
        tasks.close_search_suggestions()
        tasks.open_task(task_data['Текст'])

        TaskCard(self.driver).check_card(
            title=task_data['Заголовок'], text=task_data['Текст']
        )
