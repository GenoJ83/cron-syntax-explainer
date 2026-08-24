from src.core.cron_model import CronExpression

class CronExplainer:
    @staticmethod
    def to_natural_english(expr: CronExpression) -> str:
        m_desc = "every minute" if expr.minute == "*" else f"at minute {expr.minute}"
        h_desc = "every hour" if expr.hour == "*" else f"past hour {expr.hour}"
        return f"Executes {m_desc} {h_desc} on day-of-month {expr.day_of_month}"
