from dataclasses import dataclass


@dataclass(frozen=True)
class CourseOption:
    key: str
    label: str
    heading: str
    description: str
    next_step: str
    availability: str


def GetCoursesAction() -> tuple[CourseOption, ...]:
    return (
        CourseOption(
            key="live",
            label="کلاس آنلاین",
            heading="سر کلاس با هم بازی رو تحلیل می‌کنیم",
            description="در ساعت مشخصی آنلاین می‌شیم. موقعیت رو روی صفحه می‌بینی، "
            "حرکت پیشنهاد می‌دی و همون‌جا می‌تونی سؤالت رو بپرسی.",
            next_step="برنامه کلاس‌ها",
            availability="زمان جلسه‌ها و روش ثبت‌نام هنوز مشخص نشده.",
        ),
        CourseOption(
            key="recorded",
            label="دوره ویدیویی",
            heading="هر وقت فرصت داشتی",
            description="ویدیو رو قبل از حرکت بعدی نگه دار. اول خودت یه حرکت پیدا کن، "
            "بعد ادامهٔ درس رو ببین و با انتخاب خودت مقایسه کن.",
            next_step="فهرست درس‌ها",
            availability="عنوان درس‌ها و ویدیوها هنوز اضافه نشده.",
        ),
    )
