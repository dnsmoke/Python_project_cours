from atf.ui import *
from controls import *


@templatename('WorkTimeDocuments/timeoff:Dialog')
class Dialog(DocumentTemplate):
    """Диалог отгул"""
    employee = ControlsLookupInput(By.CSS_SELECTOR, '.controls-SuggestV', 'Сотрудник')
    reason = RichEditorExtendedEditor(By.CSS_SELECTOR, '.textEditor__textField', 'Причина')
    time_sel = ControlsInputDate(By.CSS_SELECTOR, '.wtd-TimeOff__MainTab-dateSelector', 'Время')
    save = ExtControlsButtonsDoubleButton(SabyBy.DATA_QA, 'edo3-ReadOnlyStateTemplate__saveButton', 'Сохранить')
    employee_list = ControlsButton(SabyBy.DATA_QA, 'Lookup__showSelector', 'Список сотрудников')
    time_choice = Element(By.CSS_SELECTOR, '[title="Указать часы отгула"]', 'Часы')
    cid = ControlsInputDate(SabyBy.DATA_QA, 'wtd-DayTimeSelector__dateInput', 'Время')
    time_start = ControlsInputText(SabyBy.DATA_QA, 'wtd-TimeIntervalMinutes__start', 'Время начала')
    time_end = ControlsInputText(SabyBy.DATA_QA, 'wtd-TimeIntervalMinutes__end', 'Время окончания')

    def fill_card(self, **kwargs):
        """Заполнить поля отгула"""

        self.check_open()
        if 'Сотрудник' in kwargs.keys():
            self.employee_list.click()
            from at15.pages.Staff.SelectionNew import Stack
            Stack(self.driver).select(search_text=kwargs['Сотрудник'])

        if 'Описание' in kwargs.keys():
            self.reason.type_in(kwargs['Описание'])

    def fill_card_autocomplete(self, **kwargs):
        """Заполнить поля отгула"""

        self.check_open()
        if 'Сотрудник' in kwargs.keys():
            self.employee.autocomplete_search(kwargs['Сотрудник'])
        if 'Описание' in kwargs.keys():
            self.reason.type_in(kwargs['Описание'])

    def fill_date(self, new_date):
        """Указать время в отгуле
        :param new_date: дата отгула
        """

        from at15.pages.Controls.DatePopup import DatePopup

        self.time_sel.click()
        time_dial = DatePopup(self.driver)
        time_dial.check_open()
        time_dial.date_off.start_dt.send_keys(Keys.HOME + new_date.strftime('%d.%m.%y'))
        time_dial.apply_btn.click()

    def fill_periods(self):
        """Заполняем периоды времени отгула"""

        self.time_choice.click()
        self.time_start.set_value(value='12:00')
        self.time_end.set_value(value='14:00')

    def save_card(self):
        """Сохранить отгул"""

        self.save.click()

    def check_card(self, timeoff_data):
        """Проверяем созданный ранее отгул
        :param timeoff_data: словарь Исполнитель: Описание
        """

        self.employee.should_be(ContainsText(timeoff_data['Сотрудник']))
        self.reason.should_be(ContainsText(timeoff_data['Описание']))
