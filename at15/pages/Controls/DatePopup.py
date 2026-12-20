from controls import *


@templatename('Controls/datePopup')
class DatePopup(ContainerPopup):
    """Ввод даты отгула"""

    date_off = ControlsCalendarPeriodDialog(SabyBy.DATA_QA, 'controls-PeriodDialog__header-datePickerStart', 'Время')
    apply_btn = ControlsButton(SabyBy.DATA_QA, 'controls-PeriodDialog__applyButton', 'Подтвердить')
