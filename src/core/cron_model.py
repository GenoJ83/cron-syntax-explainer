class CronExpression:
    def __init__(self, minute: str, hour: str, day_of_month: str, month: str, day_of_week: str):
        self.minute = minute
        self.hour = hour
        self.day_of_month = day_of_month
        self.month = month
        self.day_of_week = day_of_week
