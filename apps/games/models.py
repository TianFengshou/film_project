"""Game management models."""
from django.db import models


class Game(models.Model):
    """Game product entity."""

    class Status(models.TextChoices):
        CONCEPT = "concept", "概念阶段"
        DEVELOPMENT = "development", "研发中"
        TESTING = "testing", "测试阶段"
        SOFT_LAUNCH = "soft_launch", "软上线"
        LIVE = "live", "正式运营"
        SUNSET = "sunset", "停服"

    class Platform(models.TextChoices):
        MOBILE_IOS = "ios", "iOS"
        MOBILE_ANDROID = "android", "Android"
        PC = "pc", "PC"
        CONSOLE = "console", "主机"
        WEB = "web", "Web"
        CROSS_PLATFORM = "cross", "多端"

    class Genre(models.TextChoices):
        RPG = "rpg", "角色扮演"
        STRATEGY = "strategy", "策略"
        ACTION = "action", "动作"
        PUZZLE = "puzzle", "益智"
        SIMULATION = "simulation", "模拟经营"
        SPORTS = "sports", "体育竞技"
        FPS = "fps", "射击"
        CARD = "card", "卡牌"
        IDLE = "idle", "放置"
        OTHER = "other", "其他"

    name = models.CharField("游戏名称", max_length=200)
    name_en = models.CharField("英文名称", max_length=200, blank=True)
    genre = models.CharField("游戏类型", max_length=30, choices=Genre.choices)
    platform = models.CharField("运行平台", max_length=20, choices=Platform.choices, default=Platform.MOBILE_ANDROID)
    status = models.CharField("项目状态", max_length=20, choices=Status.choices, default=Status.CONCEPT)
    description = models.TextField("游戏介绍", blank=True)
    developer = models.CharField("研发团队", max_length=200, blank=True)
    publisher = models.CharField("发行商", max_length=200, blank=True)
    budget = models.DecimalField("研发预算（万元）", max_digits=12, decimal_places=2, null=True, blank=True)
    launch_date = models.DateField("上线日期", null=True, blank=True)
    icon = models.ImageField("游戏图标", upload_to="games/icons/", blank=True)
    cover_image = models.ImageField("封面图", upload_to="games/covers/", blank=True)
    app_store_url = models.URLField("App Store 链接", blank=True)
    google_play_url = models.URLField("Google Play 链接", blank=True)
    steam_url = models.URLField("Steam 链接", blank=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        verbose_name = "游戏"
        verbose_name_plural = "游戏"
        ordering = ["-created_at"]

    def __str__(self):
        return self.name


class GameVersion(models.Model):
    """Game version / release record."""

    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name="versions")
    version_number = models.CharField("版本号", max_length=30)
    release_notes = models.TextField("更新说明", blank=True)
    released_at = models.DateTimeField("发布时间", null=True, blank=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "版本记录"
        verbose_name_plural = "版本记录"
        ordering = ["-created_at"]
        unique_together = [["game", "version_number"]]

    def __str__(self):
        return f"{self.game.name} v{self.version_number}"


class GameActivity(models.Model):
    """In-game activity / event."""

    class ActivityType(models.TextChoices):
        LOGIN_BONUS = "login_bonus", "签到奖励"
        LIMITED_EVENT = "limited_event", "限时活动"
        HOLIDAY = "holiday", "节日活动"
        COMPETITION = "competition", "竞技赛事"
        COLLABORATION = "collaboration", "联动活动"

    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name="activities")
    name = models.CharField("活动名称", max_length=200)
    activity_type = models.CharField("活动类型", max_length=30, choices=ActivityType.choices)
    description = models.TextField("活动说明", blank=True)
    start_time = models.DateTimeField("开始时间")
    end_time = models.DateTimeField("结束时间")
    is_active = models.BooleanField("是否启用", default=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "游戏活动"
        verbose_name_plural = "游戏活动"
        ordering = ["-start_time"]

    def __str__(self):
        return f"{self.game.name} - {self.name}"


class CensorshipRecord(models.Model):
    """Game compliance and censorship record (版号 etc.)."""

    class RecordType(models.TextChoices):
        ISBN = "isbn", "版号申请"
        CONTENT_REVIEW = "content_review", "内容审核"
        AGE_RATING = "age_rating", "年龄分级"
        OVERSEAS = "overseas", "海外合规"

    class RecordStatus(models.TextChoices):
        PREPARING = "preparing", "准备中"
        SUBMITTED = "submitted", "已提交"
        APPROVED = "approved", "已批准"
        REJECTED = "rejected", "已拒绝"

    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name="censorship_records")
    record_type = models.CharField("记录类型", max_length=30, choices=RecordType.choices)
    status = models.CharField("状态", max_length=20, choices=RecordStatus.choices, default=RecordStatus.PREPARING)
    authority = models.CharField("审批机构", max_length=200, blank=True)
    submission_date = models.DateField("提交日期", null=True, blank=True)
    approval_date = models.DateField("批准日期", null=True, blank=True)
    approval_number = models.CharField("批准号", max_length=100, blank=True)
    notes = models.TextField("备注", blank=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "合规审核记录"
        verbose_name_plural = "合规审核记录"

    def __str__(self):
        return f"{self.game.name} - {self.get_record_type_display()}"
