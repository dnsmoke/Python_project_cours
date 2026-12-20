from atf import *
from atf.ui import *


class TaskCard(Region):
    """Карточка задачи поверх реестра. Все локаторы ограничены #popup."""

    title = Element(
        By.CSS_SELECTOR,
        '#popup [data-qa="Controls-Tabs__item"][data-name="main"]',
        'Заголовок карточки задачи'
    )
    description = Element(
        By.CSS_SELECTOR,
        '#popup .edws-taskDialog__frameEditorRoot',
        'Полный текст открытой задачи'
    )

    @report.step('Проверяем заголовок и полный текст карточки задачи')
    def check_card(self, title: str, text: str):
        self.title.should_be(Displayed, ExactText(title))
        self.description.should_be(Displayed, ExactText(text))
