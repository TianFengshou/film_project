"""Analytics models for tracking business metrics."""
from django.db import models


class FilmDailyStats(models.Model):
    """Daily statistics for a film."""

    film = models.ForeignKey("films.Film", on_delete=models.CASCADE, related_name="daily_stats")
    date = models.DateField("统计日期")
    views = models.PositiveBigIntegerField("播放量", default=0)
    unique_viewers = models.PositiveBigIntegerField("独立观看人数", default=0)
    completion_rate = models.DecimalField("完播率（%）", max_digits=5, decimal_places=2, default=0)
    new_ratings = models.PositiveIntegerField("新增评分数", default=0)
    revenue = models.DecimalField("营收（元）", max_digits=14, decimal_places=2, default=0)

    class Meta:
        verbose_name = "影片日统计"
        verbose_name_plural = "影片日统计"
        unique_together = [["film", "date"]]
        ordering = ["-date"]

    def __str__(self):
        return f"{self.film.title} - {self.date}"


class GameDailyStats(models.Model):
    """Daily statistics for a game."""

    game = models.ForeignKey("games.Game", on_delete=models.CASCADE, related_name="daily_stats")
    date = models.DateField("统计日期")
    dau = models.PositiveIntegerField("日活跃用户（DAU）", default=0)
    new_users = models.PositiveIntegerField("新增用户", default=0)
    revenue = models.DecimalField("营收（元）", max_digits=14, decimal_places=2, default=0)
    paying_users = models.PositiveIntegerField("付费用户数", default=0)
    arpu = models.DecimalField("ARPU（元）", max_digits=10, decimal_places=2, default=0)
    retention_day1 = models.DecimalField("次日留存率（%）", max_digits=5, decimal_places=2, null=True, blank=True)
    retention_day7 = models.DecimalField("7日留存率（%）", max_digits=5, decimal_places=2, null=True, blank=True)
    retention_day30 = models.DecimalField("30日留存率（%）", max_digits=5, decimal_places=2, null=True, blank=True)

    class Meta:
        verbose_name = "游戏日统计"
        verbose_name_plural = "游戏日统计"
        unique_together = [["game", "date"]]
        ordering = ["-date"]

    def __str__(self):
        return f"{self.game.name} - {self.date} DAU:{self.dau}"


class RevenueReport(models.Model):
    """Monthly revenue report."""

    class ReportType(models.TextChoices):
        FILM = "film", "影视"
        GAME = "game", "游戏"
        TOTAL = "total", "综合"

    report_type = models.CharField("报告类型", max_length=20, choices=ReportType.choices)
    year = models.PositiveSmallIntegerField("年份")
    month = models.PositiveSmallIntegerField("月份")
    gross_revenue = models.DecimalField("总营收（万元）", max_digits=14, decimal_places=2, default=0)
    operating_cost = models.DecimalField("运营成本（万元）", max_digits=14, decimal_places=2, default=0)
    net_profit = models.DecimalField("净利润（万元）", max_digits=14, decimal_places=2, default=0)
    notes = models.TextField("备注", blank=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        verbose_name = "月度营收报告"
        verbose_name_plural = "月度营收报告"
        unique_together = [["report_type", "year", "month"]]
        ordering = ["-year", "-month"]

    def __str__(self):
        return f"{self.get_report_type_display()} {self.year}-{self.month:02d}"
