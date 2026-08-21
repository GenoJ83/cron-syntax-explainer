from src.core.cron_model import CronExpression

class CronParser:
    @staticmethod
    def parse_string(cron_str: str) -> CronExpression:
        parts = cron_str.strip().split()
        if len(parts) != 5:
            raise ValueError(f"Cron expression must contain exactly 5 parts, got {len(parts)}")
        return CronExpression(*parts)
