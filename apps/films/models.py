"""Film management models."""
from django.conf import settings
from django.db import models


class Genre(models.Model):
    """Film genre / category."""

    name = models.CharField("类型名称", max_length=50, unique=True)
    name_en = models.CharField("英文名称", max_length=50, blank=True)

    class Meta:
        verbose_name = "影片类型"
        verbose_name_plural = "影片类型"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Film(models.Model):
    """Film / movie entity."""

    class Status(models.TextChoices):
        DEVELOPMENT = "development", "立项"
        PRE_PRODUCTION = "pre_production", "筹备"
        PRODUCTION = "production", "拍摄中"
        POST_PRODUCTION = "post_production", "后期制作"
        RELEASED = "released", "已上映"
        ARCHIVED = "archived", "已归档"

    class FilmType(models.TextChoices):
        MOVIE = "movie", "电影"
        TV_SERIES = "tv_series", "电视剧"
        DOCUMENTARY = "documentary", "纪录片"
        SHORT_FILM = "short_film", "短片"
        ANIMATION = "animation", "动画"

    title = models.CharField("片名", max_length=200)
    title_en = models.CharField("英文片名", max_length=200, blank=True)
    film_type = models.CharField("影片类型", max_length=30, choices=FilmType.choices, default=FilmType.MOVIE)
    genres = models.ManyToManyField(Genre, verbose_name="题材分类", blank=True)
    synopsis = models.TextField("剧情简介", blank=True)
    director = models.CharField("导演", max_length=100, blank=True)
    cast = models.TextField("主演", blank=True, help_text="多人以逗号分隔")
    status = models.CharField("项目状态", max_length=30, choices=Status.choices, default=Status.DEVELOPMENT)
    budget = models.DecimalField("预算（万元）", max_digits=12, decimal_places=2, null=True, blank=True)
    actual_cost = models.DecimalField("实际成本（万元）", max_digits=12, decimal_places=2, null=True, blank=True)
    box_office = models.DecimalField("票房（万元）", max_digits=14, decimal_places=2, null=True, blank=True)
    release_date = models.DateField("上映日期", null=True, blank=True)
    duration_minutes = models.PositiveIntegerField("片长（分钟）", null=True, blank=True)
    rating = models.DecimalField("评分", max_digits=3, decimal_places=1, null=True, blank=True)
    poster = models.ImageField("海报", upload_to="films/posters/", blank=True)
    trailer_url = models.URLField("预告片链接", blank=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        verbose_name = "影片"
        verbose_name_plural = "影片"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class FilmScript(models.Model):
    """Script associated with a film project."""

    class ReviewStatus(models.TextChoices):
        DRAFT = "draft", "草稿"
        UNDER_REVIEW = "under_review", "审核中"
        APPROVED = "approved", "已通过"
        REJECTED = "rejected", "已驳回"

    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name="scripts")
    version = models.CharField("版本号", max_length=20)
    author = models.CharField("编剧", max_length=100)
    file = models.FileField("剧本文件", upload_to="films/scripts/")
    review_status = models.CharField(
        "审核状态", max_length=20, choices=ReviewStatus.choices, default=ReviewStatus.DRAFT
    )
    reviewer_notes = models.TextField("审核备注", blank=True)
    submitted_at = models.DateTimeField("提交时间", null=True, blank=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "剧本"
        verbose_name_plural = "剧本"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.film.title} - v{self.version}"


class Copyright(models.Model):
    """IP copyright record."""

    class LicenseType(models.TextChoices):
        ORIGINAL = "original", "原创"
        ADAPTED = "adapted", "改编"
        LICENSED = "licensed", "授权"

    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name="copyrights")
    license_type = models.CharField("版权类型", max_length=20, choices=LicenseType.choices)
    rights_holder = models.CharField("版权方", max_length=200)
    license_start = models.DateField("授权开始日期", null=True, blank=True)
    license_end = models.DateField("授权结束日期", null=True, blank=True)
    territory = models.CharField("授权地区", max_length=200, default="中国大陆")
    royalty_rate = models.DecimalField("版税率（%）", max_digits=5, decimal_places=2, null=True, blank=True)
    notes = models.TextField("备注", blank=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "版权信息"
        verbose_name_plural = "版权信息"

    def __str__(self):
        return f"{self.film.title} - {self.get_license_type_display()}"
