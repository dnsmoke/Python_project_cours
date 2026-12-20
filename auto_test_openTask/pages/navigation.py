from atf import *
from atf.ui import *


class Navigation(Region):
    """Левое меню и открываемое им подменю Saby."""

    tasks = Element(
        By.CSS_SELECTOR,
        '[data-qa="NavigationPanels-Accordion__container"] a[href$="/page/tasks-in-work"]',
        'Раздел «Задачи»'
    )
    from_me = Element(
        By.CSS_SELECTOR,
        '#popup a[href$="/page/tasks-from-me"]',
        'Пункт «От меня» в подменю задач'
    )

    @report.step('Переходим в Задачи → От меня')
    def open_tasks_from_me(self):
        self.check_page_load_wasaby()
        self.tasks.should_be(Displayed).click()
        self.from_me.should_be(Displayed).click()
