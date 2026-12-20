from atf import *
from atf.ui import *
from controls import *
from selenium.webdriver.support.ui import WebDriverWait
from urllib.parse import urlsplit


class TasksFromMe(Region):
    """Реестр «Задачи от меня»."""

    add_btn = ControlsButton(SabyBy.DATA_QA, 'sabyPage-addButton', 'Создать задачу / Папку')
    search = ControlsInputText(By.CSS_SELECTOR, '.controls-search', 'Поиск задач')
    search_input = Element(By.CSS_SELECTOR, '.controls-search input[inputmode="search"]', 'Поле поиска задач')
    suggestions = Element(SabyBy.DATA_QA, 'controls-suggestPopup', 'Окно подсказок поиска')
    search_btn = ControlsButton(SabyBy.DATA_QA, 'Search__searchButton', 'Значок поиска')
    task_descriptions = CustomList(By.CSS_SELECTOR, '.edoTasksMainColumn__description', 'Тексты задач в реестре')

    @report.step('Проверяем реестр «Задачи от меня»')
    def check_open(self):
        self.check_page_load_wasaby()
        WebDriverWait(self.driver, 30).until(
            lambda driver: urlsplit(driver.current_url).path.rstrip('/') == '/page/tasks-from-me',
            message='Ожидался реестр /page/tasks-from-me'
        )
        self.search_input.should_be(Displayed)

    @report.step('Проверяем кнопку «+»')
    def check_add_button(self):
        self.add_btn.should_be(Displayed, Enabled)

    @report.step('Устанавливаем фокус в поле поиска')
    def focus_search(self):
        self.search_input.should_be(Displayed).click()
        WebDriverWait(self.driver, 10).until(
            lambda driver: driver.switch_to.active_element == driver.find_element(
                By.CSS_SELECTOR, '.controls-search input[inputmode="search"]'
            ),
            message='Поле поиска должно получить фокус'
        )
        self.suggestions.should_be(Displayed)

    @report.step('Вводим полный текст задачи без Enter')
    def fill_search(self, text: str):
        self.search.type_in(text)
        self.search.should_be(ExactText(text))

    @report.step('Нажимаем значок поиска и закрываем подсказки')
    def close_search_suggestions(self):
        self.search_btn.should_be(Displayed, Enabled).click()
        self.suggestions.should_not_be(Displayed)

    @report.step('Открываем найденную задачу')
    def open_task(self, text: str):
        # Поиск идёт порциями: ждём нужную строку, а не окончания поиска всей истории.
        task = self.task_descriptions.item(with_text=text)
        task.should_be(Displayed, wait_time=60).click()
